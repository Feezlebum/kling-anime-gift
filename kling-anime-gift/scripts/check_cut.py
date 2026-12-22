"""Offline 24 fps shot planner. Python 3.10+. Never submits a generation."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

FPS = 24
FIELDS = "shot clip generated_s in_frame frames caption_in caption_out caption".split()


def positive(s):
    try:
        n = Decimal(s)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid amount {s!r}") from exc
    if not n.is_finite() or n <= 0:
        raise ValueError("Use a positive amount")
    return n


def stamp(t):
    ms = int((t * 1000).to_integral_value(rounding=ROUND_HALF_UP))
    s, ms = divmod(ms, 1000)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def plan(path):
    shots, seen, captions = [], set(), []
    frames, seconds = 0, Decimal(0)
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        table = csv.DictReader(f, strict=True)
        if table.fieldnames != FIELDS:
            raise ValueError("Use the header from assets/cut.csv")
        for row in table:
            if None in row or None in row.values():
                raise ValueError(f"Wrong column count on row {table.line_num}")
            key, clip, gen, start, n, p, q, line = (row[k].strip() for k in FIELDS)
            if not key or key in seen:
                raise ValueError(f"Missing or repeated shot ID on row {table.line_num}")
            seen.add(key)
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_. -]*\.mp4", clip, re.I):
                raise ValueError(f"{key} needs a plain local MP4 filename")
            gen, start, n = positive(gen), int(start), int(n)
            if start < 0 or n <= 0 or start + n > gen * FPS:
                raise ValueError(f"{key} trim exceeds the source or has invalid frames")
            if p or q or line:
                if not (p and q and line) or "\n" in line or "\r" in line:
                    raise ValueError(f"{key} needs caption text and both times")
                a, b = Decimal(p), Decimal(q)
                if not (0 <= a < b and b * FPS <= n) or b - a < Decimal("0.001"):
                    raise ValueError(f"{key} has invalid caption timing")
                off = Decimal(frames) / FPS
                captions.append(f"{len(captions)+1}\n{stamp(off+a)} --> {stamp(off+b)}\n{line}\n\n")
            shots.append((clip, start, n))
            seconds += gen
            frames += n
    if not shots:
        raise ValueError("No shots")
    return shots, frames, seconds, "".join(captions)


def render(folder, shots, target):
    if not all(shutil.which(app) for app in ("ffmpeg", "ffprobe")):
        raise ValueError("Install FFmpeg and FFprobe for preview rendering")
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        parts = []
        for i, (clip, start, count) in enumerate(shots):
            src = folder / clip
            if not src.is_file() or src.is_symlink() or src.resolve().parent != folder.resolve():
                raise ValueError(f"Missing or non-local input {clip}")
            name = f"part{i:04}.mp4"
            out = Path(tmp) / name
            vf = (f"fps={FPS},trim=start_frame={start}:end_frame={start+count},setpts=PTS-STARTPTS,"
                  "scale=1280:720:force_original_aspect_ratio=decrease:force_divisible_by=2,"
                  "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
            subprocess.run(["ffmpeg","-nostdin","-v","error","-xerror","-n","-protocol_whitelist","file",
                            "-f","mov","-i",str(src.resolve()),"-map","0:v:0","-an","-map_metadata","-1",
                            "-map_chapters","-1","-vf",vf,"-c:v","libx264","-preset","veryfast","-crf","18",str(out)],check=True)
            actual = subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
                                              "-show_entries","stream=nb_frames","-of","csv=p=0",str(out)])
            if int(actual) != count:
                raise ValueError(f"{clip} is too short for this edit")
            parts.append(f"file {name}\nduration {count/FPS:.8f}\n")
        manifest = Path(tmp) / "parts.txt"
        manifest.write_text("".join(parts), encoding="ascii")
        subprocess.run(["ffmpeg","-nostdin","-v","error","-n","-f","concat","-safe","1","-i",str(manifest),
                        "-c:v","copy","-movflags","+faststart",str(target.resolve())],check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv", type=Path)
    p.add_argument("--under", help="Strict upper limit in seconds")
    p.add_argument("--rate", help="Price per generated second, one rate for all rows")
    p.add_argument("--budget", help="Maximum estimated generation cost")
    p.add_argument("--srt", type=Path)
    p.add_argument("--rough-cut", type=Path)
    a = p.parse_args()
    try:
        shots, frames, seconds, subs = plan(a.csv)
        print(f"{len(shots)} shots | {seconds} generated seconds | {frames} frames | {frames/FPS:.3f} s cut")
        if a.under and frames >= positive(a.under)*FPS:
            raise ValueError("Cut reaches or exceeds the strict duration limit")
        if a.budget and not a.rate:
            raise ValueError("--budget requires --rate")
        if a.rate:
            cost = positive(a.rate) * seconds
            print(f"Estimated video cost {cost:f}")
            if a.budget and cost > positive(a.budget):
                raise ValueError("Estimate exceeds budget")
        for path, suffix in [(a.srt,".srt"),(a.rough_cut,".mp4")]:
            if path and (path.exists() or path.is_symlink() or path.suffix.lower()!=suffix):
                raise ValueError(f"Choose a new {suffix} filename")
        if a.srt and not subs:
            raise ValueError("No captions in the CSV")
        if a.rough_cut:
            render(a.csv.parent, shots, a.rough_cut)
        if a.srt:
            with a.srt.open("x", encoding="utf-8", newline="\n") as f:
                f.write(subs)
    except (ValueError, OSError, csv.Error, InvalidOperation, subprocess.CalledProcessError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()

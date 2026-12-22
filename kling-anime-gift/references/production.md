# From a drawing to a finished scene

## Choose a route

**Using Kling in a browser.** Open Image to Video in the user's chosen service. Choose a model that takes a starting image and supports the intended frame shape. Name the scene locally, upload the approved illustration, paste its motion prompt, pick the available duration closest to the plan with room for a trim, and check the displayed price. For a match between two existing poses, use start and end frames if the selected model supports both. Download the original clip and record which take was chosen.

**Using an authorised integration.** Inspect the actual model schema before submitting. For example, [fal's Kling image-to-video reference](https://fal.ai/models/kling/v4.5-preview/image-to-video/api) documents the fields `start_image_url`, `end_image_url`, `prompt`, `duration` and `resolution`. Field names, billing and supported options depend on the route. Explicitly set duration and resolution. Use the user's local secret setup. Send only the approved scene, never a family photo by default. Use private inputs accepted by that provider. Keep the request ID in the private project. If the network drops, look up the request before starting a new job.

**No generation tool available.** Give the user one numbered prompt per shot and matching starting image, with a column for returned filenames. Explain which clip to render first and why. Once they bring the clips back, check the actual motion before editing.

## Plan the handoff

A good end frame is a new start frame with the same location, gaze and momentum. If the person is moving left to right, sketch the next shot with the destination on the right. Start the next action just before the previous shot finishes. Remove the duplicated movement in the edit.

> Example repair · The parcel is already on the floor, but the next shot shows it leaving the person's hands again. Take the last clean airborne frame and the first clean landing. Animate the missing descent, or cut directly on the contact sound to the recipient's face. Watch the two joins at normal speed.

| Symptom | Try first |
| --- | --- |
| An extra arm appears | Trim before the overlap. Use a close insert with one visible hand and the object, then return to the wide shot. |
| Looks like a random still | Check for a held storyboard pose or repeated tail frames. Continue the movement through the cut and remove the repeated action. |
| Family member changes appearance | Compare the first bad frame with the selected model sheet. Redraw the starting frame before paying for a new take. |
| Spoken language changes | Mute the unwanted clip audio. Replace dialogue separately and rebuild only the effects you need. |
| One joke ruins the pace | Listen without picture. Shorten the explanation and let the reaction fill the gap. |

## Optional offline helper

Use Python 3.10 or newer. Copy `assets/cut.csv` next to the clips in a new private folder and replace the example rows. Run from the skill directory or use the full path to the script. The filenames below are examples.

```sh
python scripts/check_cut.py assets/cut.csv --under 60
python scripts/check_cut.py film/cut.csv --under 60 --rate 0.10 --budget 6 --srt film/review.srt
python scripts/check_cut.py film/cut.csv --rough-cut film/preview.mp4
```

Each row is one continuous edit at 24 frames per second. Use a unique shot ID. The clip column is a simple MP4 filename next to the CSV. `generated_s` is the ordered duration. `in_frame` is the first frame kept after conversion to 24 fps, counting from zero. `frames` is how many to keep. Optional caption start and end are seconds within that edit. Leave all three caption fields empty for silence. Use a separate subtitle editor for lines spanning cuts.

The rate is a hypothetical cost per generated second in the same currency as the budget. Check the live quote. Each row counts as one job, including reused clips. Budget separately for retakes, different resolutions, voice and tax. The helper never calls a service. It rejects a cut exactly at the strict limit.

The optional rough cut needs FFmpeg and FFprobe. It makes a silent 720p visual check of local clips, preserving aspect ratio with padding. Short source clips fail the check. It does not overwrite an existing file. Use the preview to check pace, then add sound and export from your best sources.

## Sound and delivery

Play the recorded lines before locking the edit. Place the subtitle with the first audible syllable. Prefer one or two short lines in the lower safe area. Give each line a natural reading pause. Let music dip before a deadpan reply, then come back on the reaction. If the model invented words, remove its audio even under effects.

In an editor, layer the voice, effects and score, then export one stereo mix. If using FFmpeg with libass and a UTF-8 SRT, the following example burns in captions and omits source metadata. Use matching picture and sound lengths and a new output filename.

```sh
ffmpeg -n -i picture.mp4 -i mix.wav -vf "subtitles=review.srt" -map 0:v:0 -map 1:a:0 -map_metadata -1 -map_chapters -1 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart gift.mp4
ffprobe -v error -show_format -show_streams gift.mp4
ffmpeg -v error -xerror -i gift.mp4 -f null -
```

Inspect the actual file on a phone if available. Check the opening and ending with sound. A clean file header cannot remove an address visible in the drawing or spoken aloud.

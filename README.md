# Kling Anime Gift

**Turn a family in-joke into a Christmas anime that runs under a minute.**

[Read the guide](Kling-Anime-Gift.md) · [Download the skill ZIP](https://github.com/Feezlebum/kling-anime-gift/raw/refs/heads/main/kling-anime-gift.zip) · [See the sample episode plan](kling-anime-gift/references/example.md)

Gran says she’ll just straighten the edge of the cake. Her glasses flash. The music swells. By the time she’s finished, there’s one crumb left.

This director’s guide takes you from a memory to a short film in six stages. It helps an assistant ask one useful question at a time, keep faces consistent, plan shots for Kling, add voices and subtitles, and repair the odd frame where someone grows another arm.

## Try it in a chat

Save [the all-in-one Markdown guide](https://github.com/Feezlebum/kling-anime-gift/raw/refs/heads/main/Kling-Anime-Gift.md). Attach it to a chat that can read files, or paste its contents. Start with this message.

> Follow the attached Kling Anime Gift guide. I want to surprise my family with a funny 45-second Christmas anime. Help me find a story from one family habit. Ask one question at a time. Use fictional relatives, Japanese dialogue and English subtitles. Start with a free plan and show me the costs before making anything paid.

You can start with a sentence and skip photos entirely. Planning works in a text chat. For the finished movie you’ll need illustrations, access to Kling, an audio source and an editor. The assistant can use connected tools or give you the prompts to run yourself. Rendering may cost money and takes longer than the film’s runtime. No subscription, credits or API keys are included.

## Install the skill

### From GitHub in Codex

Paste this into a Codex chat using the [skill installer](https://github.com/openai/skills).

```text
$skill-installer install https://github.com/Feezlebum/kling-anime-gift/tree/main/kling-anime-gift
```

Start a new chat and try `$kling-anime-gift Help me make an anime for my family.`

### From a ZIP

Download [the skill ZIP](https://github.com/Feezlebum/kling-anime-gift/raw/refs/heads/main/kling-anime-gift.zip) and inspect its contents. It contains one folder called `kling-anime-gift`. The optional helper runs locally. The skill itself requires no installation script.

- **Codex** · Unzip the folder into `$HOME/.agents/skills/` for personal use, or `.agents/skills/` in a project. Check that the path ends in `kling-anime-gift/SKILL.md`. See [Codex skill locations](https://developers.openai.com/codex/skills/).
- **Other assistants that support Agent Skills** · Import the ZIP or copy its inner folder to the skills directory your app uses. If the app only reads attachments, use the single Markdown file above.

## Explore the kit

| Start here | What it gives you |
| --- | --- |
| [SKILL.md](kling-anime-gift/SKILL.md) | The guided workflow, with character, location and motion prompts |
| [Just a sliver](kling-anime-gift/references/example.md) | A fictional 36-second script with eight shots, Japanese lines and English captions |
| [Project worksheet](kling-anime-gift/assets/project.md) | A place to track approved faces, locations, dialogue, budget and revisions |
| [Production guide](kling-anime-gift/references/production.md) | Browser and API routes for Kling, continuity fixes, audio and export |
| [Timing example](kling-anime-gift/assets/cut.csv) and [optional checker](kling-anime-gift/scripts/check_cut.py) | Duration and estimated spend, SRT creation and a silent preview using local files |

If you want to try the checker, run the following from inside the extracted folder using Python 3.10 or newer. It checks the fictional sample without uploading anything.

```sh
python scripts/check_cut.py assets/cut.csv --under 60
```

Expect 39 generated seconds trimmed to 864 frames, or 36 seconds at 24 fps. You only need FFmpeg and FFprobe to render a preview.

## Keep family material private

Send the single Markdown file to a friend or offer the ZIP for installation. Keep production folders, personal images, voice takes, private links, access keys and billing records elsewhere. Check the film separately for names, addresses and identifiable details before sharing it.

This kit uses the [Agent Skills specification](https://agentskills.io/specification). The short entry file and separate examples follow the pattern used in the [OpenAI](https://github.com/openai/skills) and [Anthropic](https://github.com/anthropics/skills) public collections.

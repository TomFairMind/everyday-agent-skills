# Everyday Agent Skills

**English** · [简体中文](docs/intro/zh-CN.md) · [Español](docs/intro/es.md) · [日本語](docs/intro/ja.md) · [Français](docs/intro/fr.md)

[**Two lists. Same total. Can you spot the difference?**](skills/document-number-check/) Try a 501-row example in Document Number Check. The optional local checker uses only Python's standard library.

| What you want to do | Guide | Try asking |
| --- | --- | --- |
| Make a choice matter in a story | [Story craft](skills/story-craft/SKILL.md) | What does the narrator risk by helping? Show the cost in a single action. |
| Stage a reveal in a short film | [Short film direction](skills/short-film-direction/SKILL.md) | At which frame might the audience realise this train is a toy? Check the shadows and sound. |
| Make an instruction work on mute | [Accessible media check](skills/accessible-media-check/SKILL.md) | Which button made the click? Add the missing cue and check the replay link. |
| Check document numbers or compare two CSV files | [Document number check](skills/document-number-check/SKILL.md) | Both totals agree. Which reference numbers appear in just one list? |

## Use one guide

Open a guide and give its contents to your assistant with your request. If your agent supports directory-based skills, copy the selected folder under `skills/` into its skill directory. Keep the folder name and its `SKILL.md` together. Check for an existing folder of the same name before copying. Ask for the skill by name and start with its fictional example.

Each folder works on its own. Each guide works as plain text. Each folder includes an optional offline Python check. No installation scripts, credentials or background jobs are required. Actual playback, audio review and visual checks require a host that can inspect your source. Keep sensitive documents in an environment you trust. Ask the assistant to distinguish what it checked from what it inferred.

## Check the examples

From the repository root, run `python3 -B -m unittest discover -s tests` to check CSV record locations, trapped story branches, skipped frames and subtitle timing. For the creative guides, try [revisiting a story branch](skills/story-craft/SKILL.md#play-both-routes-after-the-choice), [trimming a reveal](skills/short-film-direction/SKILL.md#keep-the-reveal-in-sync-after-a-trim) or [catching a subtitle spoiler](skills/accessible-media-check/SKILL.md#check-the-moment-a-clue-becomes-readable). These exercises use ideas from ink (MIT), OpenTimelineIO (Apache-2.0) and Subtitle Edit (MIT). Each guide links to its reference.

[MIT license](LICENSE)

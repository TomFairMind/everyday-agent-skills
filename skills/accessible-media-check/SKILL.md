---
name: accessible-media-check
description: "Check whether a short video conveys key sounds when muted, supports precise replay of a step, and has a transcript that works without the picture. Use for caption, chapter, or descriptive transcript checks."
---

# Accessible media check

Start with one task the viewer needs to complete, such as identifying which action made a sound or returning to the start of a step. Record the source version, relevant time range, expected facts, and one case that should still work without the proposed change. Use the checks that fit the request.

## Captions with sound off

- Map speech and meaningful non-speech sounds to the source timeline. Identify what each sound tells the viewer. Use a label that describes what is heard, such as “[click]”. State a device outcome only when the source establishes it.
- Compare the original and revised captions with sound off at the intended display size. Keep the picture and timing fixed. Count missing, extra, or misleading cues. Check just before and at each cue boundary, including a similar action without the sound.
- Include a sound when omitting it removes information the viewer needs. Leave incidental sounds unlabelled when they add nothing to the task. Read the final caption track or export to verify text and timing.

## Replay a specific step

- Choose the first moment needed to follow the step. Try the available seek controls from the same starting point and count deliberate actions to reach the target. Record actual landing times and whether the landing skips necessary context.
- If seeking repeatedly misses the start, try a named chapter or timestamp link. Keep fine seeking available for points within a step. Compare against a starting point where the existing seek control already lands correctly.
- Check the landing timestamp and the caption there. If testing a player, also check the play or pause state after seeking.

## Read without the picture

- Read the transcript alone. Check that it conveys the sequence, essential visual actions, and meaningful sounds. Add short descriptions of missing visual facts at the relevant times.
- Verify each added description against the source. If the viewer only needs a sound's time and the captions already provide it, a visual description may add nothing for that task. Check that the transcript is reachable without playback.

## Synthetic example

A 12-second clip shows three identical button presses, one in each four-second segment. The button reaches its lowest point at 1.50, 5.50, and 9.50 seconds. Only the second press makes a click. The clip has no speech.

| Check | Expected result |
| --- | --- |
| Muted captions | Without a sound cue, one event is missing. A cue reading “[click]” from 5.50 to 6.75 seconds covers that event. Zero cues on the first and third presses. The cue's display duration need not equal the click's duration. |
| Replay the second segment | From 12.00 seconds, a five-second rewind lands at 7.00, past the click. A link to the second segment lands at 4.00 in one action. From 9.00, both controls land at 4.00 in one action. |
| Text-only reading | A sound-only cue gives the click's time and describes zero presses. A descriptive transcript lists all three timed presses and places the click on the second. Both convey the time of the click. |

Report what you checked, the before-and-after counts or timestamps, and any limits. A cue list or simulated clock can verify content and timing logic. Device playback, assistive technology, and viewer comprehension need their own evidence.

References for choosing relevant sounds, navigation, and visual descriptions are the W3C WAI guides to [captions](https://www.w3.org/WAI/media/av/captions/), [media players](https://www.w3.org/WAI/media/av/player/), and [transcripts](https://www.w3.org/WAI/media/av/transcripts/).

## Check the moment a clue becomes readable

Following the [overlap checks in Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit/blob/2f29b12da8002f4ada16fa7812768977d566e18f/src/libse/Forms/FixCommonErrors/FixOverlappingDisplayTimes.cs), compare adjacent cues in each language. Treat a cue as active from its start up to, but excluding, its end. An English line and its translation can be active together.

Try a reveal at 4.00 s in a 25 fps export. A translation that names the answer at 3.80 s spoils five frames. A prior cue ending at 4.00 s and a new one starting at 4.00 s share zero frames. Keep deliberate overlapping speakers distinguishable. Check the exported picture on mute for cropped characters and player controls covering the lower line. Treat timing arithmetic and playback as separate evidence.

## Can the cue stay up long enough?

Use the project's reading limit and its rule for counting characters. If either is missing, report the timing and leave the verdict open. For a millisecond track, divide the count by the maximum characters per second, multiply by 1,000 and round **up** once. Compare the required duration with the time available before the next protected cue. This check follows a rounding case in [Subtitle Edit's tests](https://github.com/SubtitleEdit/subtitleedit/blob/e1f790381fb83da6fe6af3c3bfe0754cbb4c4195/tests/UI/Logic/CpsHelperTests.cs) ([MIT](https://github.com/SubtitleEdit/subtitleedit/blob/e1f790381fb83da6fe6af3c3bfe0754cbb4c4195/LICENSE)).

For this exercise only, count both brackets in `[click]` and allow 12 characters per second. At 5,500–6,083 ms the sound is labelled on time. The display rounds to 12.0, yet seven characters need 584 ms. With a boundary at 6,100 ms, try ending at 6,084. If the next cue must start at 6,083, flag the conflict. Keep the sound aligned and review the wording or surrounding edit.

Optional check from this skill's folder using Python 3. Supply count, limit, start, end and latest allowed end in milliseconds.

```sh
python3 -B scripts/cue_budget.py 7 12 5500 6083 6100
```

Expect `too short`. Change the end to 6084 for `fits`, or keep the original end and change the boundary to 6083 for `no fit`. A result of `fits` covers only the supplied reading rate and boundary. For instance, one character in 84 ms can meet a 12-character-per-second limit while failing a project's minimum display time of 500 ms. Check minimum duration, actual frame boundaries and on-screen readability separately.

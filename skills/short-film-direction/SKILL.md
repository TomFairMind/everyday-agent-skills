---
name: short-film-direction
description: Plan shots, direct performances, or review a short film edit. Use for staging a reveal, motivating a cut, coordinating sound and captions, or adapting a sequence to another frame shape.
---

# Short film direction

Use the requested language, defaulting to the reader's language. Match the requested stage, from a shot plan to notes on an existing cut. A written plan needs no media tools.

## Decide what the viewer learns

Describe the first impression and the precise action, sound, or spatial relationship that changes it. For a slow reveal, compose the final frame first. Work backward to find the earliest moment the clue can enter the frame. Check reflections, shadows, sound, and captions for accidental hints.

When reviewing footage, identify the version and cite times you can verify. Separate what you saw and heard from your interpretation. If you only have a transcript or stills, say which parts of timing, motion, or sound remain unknown.

## Direct the difficult moment

- Give an actor a task directed at someone, such as keeping a guest from looking behind them. Try holding on the listener as the line lands.
- For a confusing cut, follow one cue across it. A glance can lead to an object, a gesture can continue in the next shot, or a sound can introduce a new space. Check the last frame before the cut and the first frame after it.
- For a camera move, distinguish what the camera reveals by changing position from what a tighter crop conceals. Inspect a frame midway through the move for exposed edges or lost eyelines.
- For a new aspect ratio, reframe each shot around the cue that carries the cut. Check the foreground and subtitle area at playback size. Time each translation so the audience can read it without learning the outcome early.

## Example — the stalled train

Proposed timing for a ten-second miniature scene. The viewer should discover the scale when help arrives.

| Time | Picture | Sound |
| --- | --- | --- |
| 0–3 s | From rail height, a locomotive stops just outside a tunnel. Keep the frame tight. | A low rumble drops away. |
| 3–5 s | Hold on a wheel spinning against the rail. | A short squeal, then silence. |
| 5–8 s | Track back. At 6 s a fingertip nudges the roof. By 8 s the table edge is visible. | A hollow tap on the roof. |
| 8–10 s | The finger lifts. The train disappears into the tunnel. | A tiny motor buzz fades. |

**Rehearsal check.** Pause just before the nudge. If the tabletop or the hand's shadow already gives away the scale, delay the pullback or change the light. Watch again muted to check that the nudge explains the restart. Then listen for motor noise before the reveal.

For an actual edit, preserve the source and any tracks the user wants kept. Review the exported sequence at normal speed before reporting a fix. Label any untested suggestions as proposals.

## Keep the reveal in sync after a trim

Use a frame count and an explicit end boundary, as in the [OpenTimelineIO timeline tests](https://github.com/AcademySoftwareFoundation/OpenTimelineIO/blob/8d601ce3c8591942306ffb65d46acddec9c6fb7b/tests/test_timeline_algo.py). At 25 frames per second, a 10-second shot contains frames 0 through 249. A clue first appears at frame 150. Remove the first 50 frames and the clue must now enter at frame 100, four seconds into the cut. Check frames 99 and 100, both translations and the sound that gives it away. A subtitle left at six seconds now misses the cue by two seconds.

If the cut lands inside a dissolve, check both source clips for extra usable frames. When only the finished mix is available, mark the transition as baked in. Review the actual export before promising that a move is seamless.

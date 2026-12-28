---
name: story-craft
description: Draft, continue, or critique fiction, scripts, and interactive stories. Use for character motivation, pacing, fair clues, continuity, and choices that feel interchangeable.
---

# Story craft

Write in the requested language, defaulting to the reader's language. Keep the author's viewpoint, tone, established facts, and spoiler boundary. If asked for a scene, start with the scene. For a critique, locate the moment where the reader's understanding shifts and show one specific revision.

## Find the decision

- Give the character an immediate want. Try the easiest way to get it. If they refuse that route, show what it would cost them or someone they care about.
- Swap two characters' lines. If both still sound right, change what one speaker is protecting, how long they wait, or which detail they volunteer.
- Compare the opening and closing moments. A change in trust or attention can carry a quiet scene. Before cutting a pause, read across the gap and check what happens to the next line's impact.

## Check what each person can know

For a continuation, revisit the last choice that changed the situation and the passage that planted any returning clue. Separate established events, a character's beliefs, and ideas for the new draft.

At a reveal, read forward from the clue. What could a first-time reader reasonably infer then? What new detail rules out one explanation? Leave room for any alternatives the evidence still allows. In close narration, give the viewpoint character a believable reason to avoid a thought they already know.

## Carry the choice into the medium

- In prose, let the viewpoint shape which detail gets noticed first.
- In a script, try replacing an explanation with an action another character can see or hear.
- In an interactive story, trace each route to the next shared scene. Check which object, relationship, or option has changed there. Distinguish a written walkthrough from a playtest.

## Example — one place at the exhibition

**Brief.** Show a narrator who wants to win but helps a rival. Leave the result open.

> The judges were two tables away when my brother's tin horse folded at the knee. He was still hunting under the table for the pin when I pulled the one from my windmill.
>
> “Try this.”
>
> His horse took three steps. I caught the sails in my lap.

**Revision check.** Cover the last sentence. The gift is still clear, but the reader has to guess whether the windmill can run. Restore it to make the cost visible. The judges have yet to decide.

## Play both routes after the choice

A clue can leak when two branches rejoin. Adapt the visit tracking in [ink's story state](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/ink-engine-runtime/StoryState.cs) into a two-pass read. Write down one fact learned and one action spent on each route. Save at the join. Reload and revisit it once. Listen for a character knowing something they never saw, or for a one-off action that repeats.

| Route into the station | First visit to the platform | After a reload |
| --- | --- | --- |
| Exchange the only token for a locker key. Read the letter. | “She's on the night train.” | The clue survives. The machine gives no second key. |
| Keep the token. Walk past the locker. | “Which train was hers?” | The question remains. The token can still buy one key. |

Try removing the route condition from the first line of dialogue. The second route now gives away the answer. A tabletop read can catch the leak. To check an actual game's save files, run both routes in its build.

## Can the reader still leave?

When a story promises an ending, start at the opening and mark every reachable situation. Then trace backwards from each intended ending. A situation marked only on the first pass can trap the reader even when every page has a choice. This extends the reachability and cycle checks in [twine-mcp](https://github.com/Unveil-gg/twine-mcp/blob/fcc0676e857612f67e28a93cb8b3765fd7130551/src/tools/analysis.ts) ([MIT](https://github.com/Unveil-gg/twine-mcp/blob/fcc0676e857612f67e28a93cb8b3765fd7130551/LICENSE)).

At the gate you can board or wait. Waiting sends you to the hall, where the only option is to wait again. Give the hall an exit that suits the scene, perhaps a conductor calling the last train. Keep the option to wait. If the conductor requires a ticket, list the hall with and without a ticket as separate situations and give each its actual choices.

Optional check from this skill's folder using Python 3. Pipe a JSON map of situations and available destinations to the script. Name the start, then every intended ending. Give each ending an empty list.

```sh
echo '{"gate":["board","wait"],"wait":["hall"],"hall":["wait"],"board":[]}' | python3 -B scripts/route_check.py gate board
```

Expect `hall` and `wait` under `no_exit`. Change the hall's choices to `["wait","board"]` and the list clears, even though the loop remains. Check `unreachable_endings` for endings that no route reaches. An intentionally unresolved scene can count as an ending. The map tests possible exits and assumes the choices you listed are available. Verify conditions in the playable story.

Use a unique JSON key for every state. For instance, name the two variants of a lobby `hall_paid` and `hall_unpaid`. The checker rejects duplicate keys so an exit cannot silently replace a trapped branch.

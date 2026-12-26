---
name: game-animation
description: "Author, tune or diagnose game animation, locomotion, pose transitions, foot and prop contact, character acting and gameplay cameras. Use for movement that slides, pops, feels late or obscures intent. Character construction, skin weights and static equipment fit belong to game-characters."
---

# Game Animation

Inspect the requested action in the current build. Gather the rig or sprite sequence, input route, movement owner, gameplay events, cancel rules and camera settings. Preserve established controls and simulation timing unless changing them is in scope.

For new game development, use the lead's inspected player-camera concept before writing game code. When leading alone, create, save and inspect that view yourself. Reopen an existing target on continuation. Handle focused clips, fixes and reviews directly. Use original or cleared material, retain credits and avoid extra spending or publication.

For visible humans follow the lead's `references/human-performance.md` when available. For armed travel compare body mechanics at fixed foot paths before adding cloth. Give the lead distinct player-input evidence for supported walking, jogging, entering guard, landing and missing a strike, and taking damage through recovery. Track the same performer throughout. An opponent's flinch only proves the opponent's reaction.

## Direct the action

Choose a source that covers the required stances, load, speed and transitions. Check licensed motion on the destination skeleton. Prefer a few carefully authored starts, stops and pivots when coverage is sparse. Reserve procedural correction for contact and variation. If the source already reads as stiff, rebuild its poses and spacing before tuning blends.

Watch a representative take at normal speed. Mark input, first visible response, commitment, contact and earliest usable follow-up. Block held silhouettes at gameplay size. Show which limb initiates, where the pelvis takes weight, what resists and how momentum settles. Add breakdowns to clarify arcs. For sprites, vary exposure and redraw difficult turns. Snap once after projection.

For acting, give both participants a decision. A ferryman about to push off sees a passenger running. His gaze leads, his pole stops short and he braces the boat. Hold the passenger's reaction in frame. Check that the choice reads muted. Restore sound and verify the pause against the spoken beat.

## Locate the first bad frame

Replay matched input through source, import, retarget, controller, blends, procedural corrections and camera as applicable. Compare at equal elapsed times. Identify static deformation faults for character repair. Correct the first failing stage within scope.

- Give travel one owner. Match stride phase to displacement after collision relative to the support. Enter turns on the loaded foot. Test taps, reversal on either foot and release against a wall.
- On a rotating ferry, a planted boot can travel in world space. Transform the evaluated heel into deck space throughout its intended plant. Check peak drift, total path and penetration, then track the ball separately through toe-off. Compare before and after at matched rates. Without traces, use a deck seam and fixed side view.
- Interrupt either side of contact. Keep irreversible outcomes on the simulation timeline. Check that a skipped frame or outgoing blend preserves exactly one committed result.
- Test cornering and rapid reversal. Tune follow and obstruction recovery without hiding the next threat. Recheck reduced motion, aim and control return.

Return changed clips or code, build and replay route, continuous player-view evidence, measured results and outstanding gaps to the lead or requester.

Resolve optional resources from the `$game-studio` directory if available or supplied by the lead. Standalone work can proceed without it. See `references/motion-direction.md` for contact sampling with `scripts/check_contacts.py` and `references/character-scenes.md` for handoffs.

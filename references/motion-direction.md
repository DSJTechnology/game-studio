# Direct character motion

Use for a visible player, companion, enemy or featured performance. Work through one connected sequence from the real camera before scaling the animation set. A still image establishes the look. Choose a motion reference for the timing as well.

## Find the performance before smoothing it

1. **Study a comparable action.** Use authorized footage, a reference you can act out safely, or original timed drawings. Match speed, load, surface and view. Mark where attention moves, which part initiates, where weight goes, what resists and where the action settles. Keep playback at real speed for the first and last look. Use individual frames to locate the cause of a misread.
2. **Block the fewest telling poses.** Try two takes of the same action at the same gameplay timing. Work in silhouette with held poses at actual screen size. Check the line through head, chest, hips and support, the empty space around working hands and the direction of force. Add a breakdown pose where the path is unclear. Preserve pauses and sudden acceleration when adding frames. Avoid smoothing an entire action at a constant rate.
3. **Give each person a habit with a reason.** A scout checks the exit before offering the key, keeps it near the body until the recipient reaches, then turns to leave. A guard opens the hand early and watches the recipient take responsibility. Keep the actual transfer frame the same. Carry the priorities into a different task, such as answering a knock. Pressure can interrupt a familiar habit. Avoid repeating a signature flourish everywhere.
4. **Check identity and appeal separately.** Show unlabeled takes in shuffled order, muted and without effects. Ask what each actor intended and which detail gave it away. Can the reviewer match their response to the knock to the earlier handoff? Restore costume, sound and HUD. Ask which movement is worth seeing repeatedly and which becomes irritating. One observation can expose a wrong reading. Record it as qualitative evidence. Restore the full mix for [story performance](character-scenes.md#direct-both-sides-of-a-thought).

## Use a pipeline the team can finish

- **Small motion library.** Author decisive poses, contact markers and the transitions players trigger most. Keyframe directly or clean up suitable licensed clips. Match the destination rig's proportions and retarget in a consistent rest pose. Compare source and export at the same elapsed time. Inspect limb twist, grip, pelvis travel and deformation before adding procedural motion.
- **Large compatible library.** Consider motion matching only with coverage of the needed starts, stops, turns, stances, speeds and actions. Evaluate current feet and hip motion against desired travel and facing. Inspect the actual selections during short taps and reversals. Repeated switching, missing coverage and hard corrections need attention. Check search cost and memory in the target build. A new selection system cannot create an absent performance.
- **2D and stylized.** Hold the key drawings long enough for the action to read. Vary spacing through contact and settle. Align soles and weapon tips to the world across frames and directions, preserving purposeful smears. Recheck at native resolution with the real camera snap and final costume. For limited rigs choose an authored replacement pose where warping would distort anatomy.
- **First person.** Give the hands a physical task. Keep the sight line and contacts credible at the supported fields of view. Inspect recoil, cover, grip changes, camera motion and follow-up control together. Use the visible body or shadow to check continuity where applicable.

## Build the transitions players actually use

| Situation | Direct the motion | Stress the transition |
|---|---|---|
| Walking into a run | For typical human walking, show trailing push-off as the leading leg accepts load. Transfer the pelvis through support, bend the knee and let the chest respond. Compare the overlap with reference. Allow flight where the run calls for it. | Step from rest, tap for less than a stride, accelerate, release on either foot. Check the first step and last brake. |
| Turning and stopping | Enter on a compatible support phase. Let the free foot step around a loaded pivot. Take a braking step when blending would cross the legs. Match phase to achieved travel relative to the ground, excluding platform motion. | Reverse on each foot, aim through a turn, strafe on a slope, hit a wall and brace, then move off again. |
| Falling and landing | A ledge drop skips push-off. Enter descent on actual vertical reversal. Reach for reachable ground based on remaining distance. After contact use impact speed and time since touchdown for compression and recovery. | Jump under a ceiling, lose the expected floor, land moving, act at first legal recovery. |
| Striking and receiving | Load through the supporting leg, drive hip and chest, accelerate the reach, then catch the weight. Resolve a block, hit and miss with different follow-through. Compare body, sweep, hurt volume and target response. | Keep gameplay timings fixed. Watch without effects, then add sound and effects. Interrupt either side of contact and confirm exactly one permitted result. |

Choose one travel owner. Keep important effects such as damage, resource use and ownership on the authoritative action timeline. Blending can stop evaluating a departing clip before a late animation event fires. Set hand, gaze and movement priorities during interruption. For a prop, use the [handoff check](character-scenes.md#direct-both-sides-of-a-thought).

## Find the first broken stage

Replay the same input and camera. Add each relevant stage back in sequence. Save short matched takes around the first divergence.

| First weak take | Inspect or rebuild first |
|---|---|
| Source poses, before import | Intent, force path, pose contrast, arcs and spacing. Reblock a stiff source. |
| Imported clip on its original skeleton | Scale, bind pose, joint axes, missing curves, frame sampling, compression and root extraction. |
| Retargeted character alone | Rest alignment, limb proportions, weights, flattened hip travel, locked spine and hand reach. Disable procedural corrections for this comparison. |
| Character moving in the world | Actual travel after collision, phase, body facing, starting foot and time base. |
| Transitions, aiming and action layers | Entry pose, crossfade, masks, overrides, cancel priority and outgoing events. |
| Foot or hand correction | Reach, pole direction, pelvis height, anchor release and knee pop near full extension. Reduce an excessive correction. |
| Final outfit and gameplay view | Cloth hiding the step, prop intersections, projected size, camera follow, frame pacing, effects and silhouettes. Compare plain and costumed versions. |

## Measure a whole plant

First check whether the **intended** support pattern suits the gait. Mark expected heel, ball or toe intervals from reference and authored contacts. Compare single support, overlap, flight and recovery in the recording. A motion can have steady anchors and still miss the weight transfer. Do not infer a plant solely because a point happens to be close to the floor.

For sampled motion export final evaluated points after blending and corrections. Transform to a continuous frame fixed to the supporting surface. Use X and Z along the surface and Y as signed height. Remove platform translation and rotation. Start a new interval at a surface or pivot change. Set tolerances in the project's units based on scale, reference, projected visibility and sampling rate. Include failed or missing plants. Avoid choosing whichever endpoint moved least on each frame.

Run `python -B scripts/check_contacts.py trace.json` from the skill folder. The [helper](../scripts/check_contacts.py) shows a minimal trace with `--help`. Use separate overlapping intervals for a rolling heel and ball. Inspect maximum drift from the initial anchor, total travel even if it comes back, clearance, penetration and sample gaps. Test a stationary pivot on a moving support and a deliberately sliding pivot. Compare rates at the same speed. A millimeter per frame over 30 intervals is three centimeters. Path length is sensitive to sampling noise. Verify questionable results in the clip before choosing a correction.

When the engine cannot export points, use a fixed side camera, a visible surface mark and a second view. Track one loaded point from initial contact through release. Describe visible motion and unmeasured quantities honestly. Return to [normal-speed play](animation-and-game-feel.md#reject-rigid-or-incomplete-performances) for acceptance.

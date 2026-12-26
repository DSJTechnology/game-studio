# Animation, camera and game feel

## Build one responsive action

Tune movement and camera with the real input device before scaling up content. Identify when input is read, when the player sees acknowledgement, when the rule resolves and when control returns. Separate presentation latency from intentional windup. Buffer brief early inputs where they express a clear intent. Define cancel windows and priority for simultaneous actions.

Start with the [intended sensation and its opposite](immersion.md#make-contrasts-playable). Give each distinct body, load or locomotion mode an authored response. Tune acceleration, steering authority, traction, carried momentum, braking, impact resistance and recovery together. Share code and clips where suitable. Check a start from rest, a turn at speed, an abrupt reversal, a stop against cover and the first action out of each. A speed multiplier alone rarely conveys mass or agility.

Run the same route with matched input and terrain. Log input receipt, first pose or movement change, actual path after collision, commitment, earliest accepted follow-up and first action executed. Try pressing just before, inside and after a cancel window. Compare the intended response with player-visible motion. Distinguish simulation ticks from presented frames and end-to-end hardware latency. Use measured differences to diagnose sluggishness or accidental cancels. Tune to this game's tempo.

Use one timeline or authoritative simulation event per action across gameplay, animation, sound, UI, camera and VFX. A frame skip must still process an event crossed during the update. Avoid granting rewards or applying damage twice when animations loop or blend.

For [combat](combat-design.md), review the movement and weapon path without effects first. For [pixel rigs](pixel-rig.md), keep simulation and joints continuous and snap only the final projected drawing. Give loose clothing, hair or tassels a delayed reversal and settling pose. Match the weapon trail to the swept tip and the impact cue to the resolved hit.

| Beat | What should agree | What to test |
|---|---|---|
| Intent | Facing, target, pose, anticipation sound and input feedback | Wrong target, interrupted start, missing resource |
| Commitment | Body weight, travel distance, readable danger and escape route | Turning, braking, moving platforms, low frame rates |
| Contact | Actual collision or rule change, impact pose, target response and sound | Hit and miss, multiple targets, walls, exactly-once cost |
| Recovery | Momentum, follow-through, permitted next action and control return | Repeated presses, cancel, pause, defeat and transition |

For a puzzle swap, the same beats can be pickup, preview, settle and chain resolution. Use genre-appropriate feedback. A long animation should never hide a decision the player needs to make.

## Motion and contact

For animated characters use [motion direction](motion-direction.md) to choose a viable source, block distinctive performances and diagnose the first stage where the motion degrades. Compare behavior across two actions. For planted feet or prop contacts [measure the full support interval](motion-direction.md#measure-a-whole-plant) when sampling is available. Recheck what the camera shows even if slip measures zero.

Build an action list from what players actually do. Cover entry, hold, commit, miss, damage, interruption and return to control. Include ordinary world interactions such as handling gear, opening a door, using a potion or starting a conversation. Assign each a change in pose or object motion, timing, feedback cue and audible detail where meaningful. For [character performances](character-scenes.md), inspect the actor and the recipient together at normal speed. Use shared clips only when their timing and intent fit.

For physical [sound effects](foley.md), pass the actual contact position, material, relative speed and event identity to audio alongside VFX. An animation marker can propose contact. Check that the surface is there before firing a step, splash or impact. Test the same motion with a missed contact.

- For locomotion match stride phase to actual displacement after collision. Plant feet during weight-bearing, shift the pelvis over support and let joints follow anatomical limits. Test starts, stops, reversal, slopes, ledges, jumps, landings and changes in speed. Distinguish airborne motion from ground cycles.
- Choose a single owner of travel, such as the physics controller or root motion. Reconcile that motion with prediction, collisions and animation. Use IK or authored offsets for hands, grips and feet where needed. Inspect clipping and extreme poses from side and chase cameras.
- For vehicles align wheel travel, suspension and steering with speed and surface response. Convey mass through acceleration, weight transfer, inertia and recovery. Use secondary motion sparingly, with damping that settles at rest.
- Keep silhouettes clear at decision points. Preserve the timing of a dodge, hit or pickup while improving poses. Add hit reactions, timing accents, particles and sound after the mechanical result is correct.

## Reject rigid or incomplete performances

Record the exported character from the play camera and a side view. Watch at normal speed, then step through the transitions. Review the character players see most, a secondary role and an ordinary enemy. Do this before copying a rig or motion set.

- **Walk through a turn.** Follow a planted heel through sole support and toe release against a floor seam. Check pelvic shift over the loaded leg, bent elbows, opposing shoulder rotation and relaxed swing. Mix unequal strides and pivots as direction, load and speed change. Reject rigid alternating limbs, feet cycling at a wall, a torso gliding over marching legs or a turn that drags both feet.
- **Leave and regain the floor.** Try standing and running jumps, a low ceiling and a drop from a ledge when supported. Match compression and push-off to actual launch, fold the trailing leg, change silhouette near the apex, anticipate ground contact, absorb weight and blend into the player's next input. Never keep cycling a ground gait in the air. Avoid adding input delay to show anticipation.
- **Commit and react.** Read intent from the feet, pelvis, spine and reach. A shield rush drives from the back leg, a caster steadies before release, an agile attack plants on a flank. The recipient blocks, recoils, buckles or falls in the direction the result implies. Test interrupted, lethal and simultaneous hits. A defeated actor must stop acting, visibly resolve defeat and leave an intelligible aftermath before cleanup. Preserve any recovery or loot target.
- **Rest and restart.** Put the prop in the hand and give the body a reason to pause. Interrupt at different points, then resume movement. Inspect grip, stow, posture, resource count and recovery together. Adapt these beats for 2D, first person and intentionally stylized work.

If motion still reads like a marching toy, revise the locomotion clips, joint curves, blend logic or rig itself. Compare the same route before and after. A single attractive gesture cannot clear a full-body movement defect.

## Camera and review

Frame where the player needs to look next. Tune follow damping, look-ahead, dead zones, pitch and field of view against speed. Prevent camera penetration, abrupt zoom, hidden threats and disorienting resets. Keep cosmetic shake separate from deliberate weapon recoil. Show aim changes where the next shot will actually land. Support reduced motion, preserve orientation and avoid strong default blur.

Capture normal play plus rapid turns, tight spaces and interruptions. Inspect at speed and frame by frame. Compare button-to-feedback time, actual contact, foot slip, camera obstruction, visible recovery and repeated cues. Test at different frame rates and after tabbing away. Fix the largest mismatch and recapture the same sequence.

Examples include [Guerrilla on gameplay animation](https://www.guerrilla-games.com/read/guerrilla-spotlight-fede-romero) and [Sandfall's shared action sequences](https://www.unrealengine.com/developer-interviews/clair-obscur-expedition-33-autonomy-creativity-and-community-key-to-sandfall-interactives-success).

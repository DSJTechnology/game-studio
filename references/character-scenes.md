# Character performance and live interactions

Use for games with visible characters, hubs, conversations or character-driven services. Select the parts that fit the camera and medium. Set the bar from the brief and art benchmark. A simplified aesthetic is a design decision. Never recast missing anatomy, articulation or material work as a style after the fact.

## Prove one character under the hardest camera

Before producing a roster, choose the character whose face, hands, movement or equipment will be most exposed. Add a face-level acting study and a full-body action pose to the [player-view benchmark](concept-art.md). Match one identity across those views and the actual export. Show the team the moving, integrated result before building variants.

For a human hero, apply the [body and performance study](human-performance.md) to the same character across travel, action and the return to control.

1. **Choose a viable production route.** Inspect authorized source art, professionally rigged models, licensed motion and the tools available for original sculpting, retopology, rigging and animation. Check rights, likeness, redistribution and budget before importing. When the brief calls for natural human motion, use continuous deforming anatomy, a weighted skeleton and authored or retargeted performance. Test the engine importer on a shoulder twist, wrist grip, talking face and cloth bend. Keep rigid motion for appropriate items such as plates, buckles and weapons.
2. **Inspect structure.** Check mass and proportion at the skull, neck, rib cage, pelvis, knees and extremities. Look at eyelids, mouth corners, hairline, knuckles, thumbs and actual finger contact with the prop at the closest intended view. Reject interchangeable heads, tube limbs, mitten grips, floating accessories, unmotivated seams and a glossy plastic response across skin, cloth, hair and metal. A custom mesh generator, high triangle count or smooth shading alone establishes none of these qualities.
3. **Inspect performance.** Run the [whole-body tests](animation-and-game-feel.md#reject-rigid-or-incomplete-performances) on idle into a start, turn, stop, reach, action, interruption, impact and recovery. Use distinct balance, cadence, gesture and silhouette for each role. Inspect shoulder and hip deformation, planted feet, pivot drift, weight transfer, gaze, breathing and clothing collisions. Review front, side, rear and three-quarter views, then close and gameplay footage. For 2D use authored poses, expressive silhouette changes, stable contact points and appropriate directional coverage.
4. **Test without decoration.** Hide particles, floating labels and camera shake. Can a reviewer identify intent, windup, release, hit direction, interruption and recovery from the performance? Bring back HUD and effects. Check that highlights support the motion and the next decision is still visible. Mark failure when gameplay resolves before the gesture or every action uses the same torso bob.

If the first character fails, change the asset or motion pipeline while only one character depends on it. Rebuild the weak anatomy, weights or key poses. Do not multiply a flawed base across the cast. Use [asset validation](3d-asset-production.md) and compare the imported motion to the source. If the required quality remains out of reach, preserve the playable build and identify the exact missing work.

## Direct a conversation from approach to departure

Use [story and voice direction](story-and-voice.md) before staging. Prove a complete exchange works as writing, with its motivation, decision and consequence understandable on a first visit. Stage that exchange, then test it once at natural pace and once using skip.

For important spoken exchanges, author playable beats. Keep everyday barks and repeated transactions short. A useful line record includes speaker, listener, intention, prop or gesture, look target, camera, subtitle, optional voice cue, advance rule and consequence.

| Beat | What the player sees and hears |
|---|---|
| Approach | The speaker is doing something purposeful. An unobtrusive cue appears in range. Nearby actors keep working. |
| Acknowledgment | Interaction commits to one speaker. They finish a safe motion, look up, turn and make room. A utensil lands, leather shifts or a greeting acknowledges the player. |
| First line | Ease to a clear two-shot or over-the-shoulder view. Keep eyelines, screen direction and personal space consistent. Test a wall, short actor, crowded doorway and mismatched heights. Use the unobstructed play camera if a cut would clip. |
| Exchange | Hold through a thought. Change framing on a meaningful shift of speaker, intent or emotion. Show the listener thinking or reacting. Vary pauses, hand use and body orientation. Avoid cutting on every line or looping one generic mouth motion. |
| Choice | Show the name and a short, readable lower-screen subtitle. Reveal words or phrases with the voice or an adjustable reading cadence. After the thought lands, place response options beneath it, clear of faces and hands. |
| Consequence | Let the character visibly react. Update the relevant relationship, information or task once. Follow through later in behavior or dialogue. |
| Return | Restore the previous camera, field of view, controls, cursor and movement state. Resume the interrupted job from a sensible step. Preserve the player's heading. |

Keep acting, camera blends, text reveal and audio on an updating presentation clock if combat or navigation is paused. Do not return early from all updates when a dialogue layer opens. One press reveals the current line, a fresh press advances it, and a distinct deliberate input commits a choice. Provide instant text, text speed, subtitle sizing, replay or history where helpful, skip and reduced camera movement. Allow interruption and re-entry without orphaned audio, repeated rewards or stuck input.

Choose a consistent voice policy for each kind of scene. Listen to both sides of the complete exchange in the packaged mix before expanding voice work. Synchronize phrasing, mouth poses and pauses. Lower competing sounds and stop superseded lines. Without voice, carry the beat with expressions, acting, pauses and audible world details. Avoid repetitive text chirps. Verify [uninterrupted delivery and alternate branches](story-and-voice.md#first-play-acceptance).

## Direct both sides of a thought

For the [turning point](story-and-voice.md#give-a-recurring-character-a-life-across-scenes), block the scene with two actors and the object or threat between them. Place the camera where the player can see the cause and the response. Decide whose decision owns the shot. Sometimes the listener needs the close view while the speaker finishes offscreen. Preserve the player's view and ability to act where danger continues.

**Try a silent take.** The apprentice offers the rope. Tess reaches automatically. He starts to let go. She notices his raw palms, turns the bag so he can take the handle and releases it only when his grip closes. Keep the focus on his reaction long enough to see what has changed. Compare a take where she keeps the rope. Remove business that obscures the decision. For distant sprites change the outline, hold and prop position. In first person use the visible hands, the other person's eyeline and spatial sound.

- **Direct attention.** Choose what each actor is doing just before a cue. Give the listener time to notice, process and act or withhold a response. Let a thought carry across a cut, a line change or the player's pause. Avoid resetting every non-speaker to neutral, playing a gesture for each syllable or turning every head toward the camera. During a long choice allow a sustained pose with small purposeful adjustments.
- **Time the take.** Use stable beat IDs such as `rope.offer`, `rope.grip` and `rope.release`. Bind gaze, hand keys, camera, sound and prop state to those IDs. Drive voiced beats from actual phrase timing, including pauses, and unvoiced beats from authored durations. Keep text reveal independent. Never use translated sentence prefixes, text length, a global sine wave or the subtitle's finished flag to drive the performance. Retime translated takes at their stressed words.
- **Resolve contact.** Choose one owner for the prop and define the second grip on it. Show approach, thumb and finger closure, load transfer and release. Preserve the world transform when switching parents. Blend corrections out. Check short and tall actors, interruption while both hands touch, rollback before commitment and return after it.
- **When faces are readable**, start with intention in the eyes, head, breathing and posture. Refine jaw opening and lip shape separately against the recording. Preserve visible closures on m, b and p, the lower lip meeting upper teeth on f and v, and a genuine pause. Check transitions into adjacent sounds. Avoid uniformly chattering mouths. Use selected face drawings or a change in posture at small scale.
- **Break the timing deliberately.** Try instant and slow text, muted speech, a text-only line, different wording, a long hold and skipping on each side of the handoff. Finish or cancel presentation safely. The correct owner, memory, rewards, audio and restored controls must survive each route. Return to normal speed with sound for the final judgment.

**Review the silent and voiced takes separately.** Withhold the brief. Ask what each person noticed, when their intention changed and which movement showed it. Then restore the mix and ask what became clearer, distracting or redundant. Repair the blocking if the intended physical event is invisible. A private motive can stay ambiguous.

## Build a place that works without the player

For a social hub, draw a small plan with connected spaces that serve different purposes. Give residents work stations, destinations and relationships. Reserve approach points and props so two actors cannot occupy the same stool. Vary schedules and starts. A cook stirs, tastes, carries and serves. A smith inspects a blade, clamps it and hammers in sync with metallic impacts. A returning companion may stop to eat or approach privately. Each can finish a motion, briefly attend to the player, then return to work.

Watch from the entrance without interacting for a complete work sequence. Walk past, speak, cancel, return from an expedition and revisit after consequences. Reject synchronized head tracking, fixed rows of greeters, random wandering, everyone following the player and a crowd that freezes during a conversation.

Make service interactions recognizable in the scene. At a shop, the vendor acknowledges the player and presents goods with distinct icons, price, stock, affordability, comparison, intended recipient and immediate purchase feedback. Preview the change before spending. Return focus correctly on cancel. Use a visible exit, map table or door to begin travel when the world implies one. Shortcuts may supplement the world action.

## Prove it at normal speed

Capture unbroken approach, turn, exchange, choice, reaction and departure. Also capture the fastest allowed skip and test leaving or being interrupted. Watch with and without captions where voiced. Listen to the default in-game mix from the player camera. A portrait over a frozen world, a log saying “talked” or an edited trailer leaves this check open. Recheck staging after animation, localization or camera changes.

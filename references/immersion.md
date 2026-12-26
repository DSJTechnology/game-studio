# Game feel, immersion and quality of life

Use at direction, first play, the first finished interaction and release. Apply it to the whole game, including the quiet parts. In a focused improvement task, test the affected experience and nearby transitions.

## Decide what the player should feel

Write one sentence in the player's voice describing who they are, what they can count on and when they feel vulnerable. Name the pace and emotion of an ordinary minute, the shift under pressure and the feeling after it passes. Translate each into a behavior a player can notice. “I can carry a smaller foe through a doorway, but I have to choose my line before I charge” guides both implementation and testing.

Walk the journey from first input to return after failure. List the verbs that carry the fantasy, including frequent small ones like turning, reaching, browsing, stowing and waiting. Reuse the [action timeline](animation-and-game-feel.md) and existing design notes. For each distinct role, tool, material or mode that matters, answer these questions.

- What does the player do? What changes immediately, where does the action commit and what can they do next?
- How do the body, object, camera, interface and sound express that same intent? Which signals should recede?
- What does the world do in response? What remains when the player looks back? What happens on a miss, cancel or interruption?
- How would a player notice a poor imitation? Set a concrete failure condition and a repeatable test before coding.

Give implementation workers the answers. Keep the first playtest reviewer free of hints. Build the control and consequence first, then integrate performance and presentation on the same events. Carry the same character through walking, fighting, handling objects and interacting with menus. Avoid applying one stock controller, animation speed or effect preset to a roster.

## Make contrasts playable

These examples describe tests for matching fantasies. Adapt them to the actual brief. Never add combat, extra classes or a hunger system solely to satisfy a check.

### Light rogue and plated warrior

Use the same starting mark, input device, bend, incoming glancing blow and queued follow-up. Acknowledge both presses immediately. Track the first visible response, travel over time, ability to redirect, collision result, earliest successful follow-up and stopping distance.

- **Rogue.** Load low, push off sharply, shift weight through the turn and plant into an early follow-up. Let a skilled player cut an angle and act before the counter. Short cloth and foot sounds leave space for the next cue. A failed sidestep exposes the risk.
- **Warrior.** Show the brace immediately. Build speed through planted strides and committed steering. Carry momentum through a light hit, displace a valid obstacle if the rules allow, and settle through a heavy braking step and armor movement. Show what can stop a charge. Respect walls, hard counters and the promised interruption rules.

Replay with reduced effects. Reject interchangeable outcomes, delaying input to imply mass, skating through contact or a heavy character who only loses speed. The player should find a different good play for each body.

### Heavy weapon

Separate the trigger, weapon cycle, projectile travel if any, contact and return to aim. Show the brace, directed recoil, recovery and weight of the mechanism. Match the report and room response to the firing position. Resolve the target's motion, material response, sound and hit confirmation at actual contact. A missed shot still kicks. An empty trigger cannot fake a discharge.

Fire a second aimed shot as soon as practical. Test a miss, two relevant surfaces and an interruption during recovery. With optional shake disabled, the player should still read the weapon's force, manage the next shot and distinguish a hit from a miss. Keep sight and control reliable. Excess volume, violent camera motion and full-screen flashes can obscure the very impact they try to sell.

### Ghostlike stealth

Direct entry, sustained movement, suspicion, discovery and exit. For a supernatural character, fade the body and gear to a readable translucent silhouette, soften foot placement, change the glide and ease the surrounding mix down. Bring useful footsteps, breathing and detection cues forward. Let the HUD recede while retaining essential information. For grounded stealth use cover, posture, light and sound appropriate to that world.

Keep the player's mix and opacity separate from actual visibility, noise and AI or remote-player perception. Repeat one patrol crossing normally and in stealth. Check what a guard can see or hear, what gives the player away and how the player knows. Test bright and dark backgrounds, rapid toggles, interruption, death and reload. Restore movement, equipment, materials, mix, camera and controls to the correct state once. Preserve warnings and offer legible alternatives with reduced effects or sound off.

### Eating an apple

Give a small action the same care as a finishing move. Reach to a real location, establish grip, lift the fruit to the mouth, take a bite, show the missing piece, chew and lower or stow the remainder. Time the crunch to contact. Let personality show in a glance, hurried bite or deliberate wipe. Match the visible detail to the camera. First-person hands or a few expressive sprite poses may tell the whole story.

Choose exactly when the inventory and benefit change. Interrupt just before and just after that point. Inspect hands, prop, sound, inventory, effect and return of control in both cases. Reject ghost props, duplicate rewards or a generic notification as the entire act. Preserve an efficient repeated action, with interruptible flourish where appropriate.

## Let the world continue

Choose a small detail that belongs to this world and let it change with the story or state of play. A party might pass an apple around the fire before a journey. After a difficult return, a companion quietly sets aside a share for an absent friend. An empty place, a line in the provisions ledger and a pause in the work rhythm can carry the same fact. Let the player notice it without a forced cutaway or tutorial. Check the next visit for continuity and retire one-time gestures.

Watch without input, intervene, leave and return. Pick a detail rooted in this place that changes independently, responds to the player and leaves a trace for a sensible duration. A smith pauses a blow to listen, rests the hammer, then resumes at the unfinished piece. Other workers keep their own pace. Use [live scene direction](character-scenes.md) for characters. Allow intentional stillness, pauses and silence.

Apply the same principle in quiet or abstract games. A clerk can slide a loose slip between pages but has to guide a heavy ledger onto a shelf. The shelf settles, an index entry changes and the next search reflects the new location. In a board game compare a valid placement with a blocked one. Show preview, resistance, settlement and the changed next move. Tie the [interface](interface-direction.md), objects, timing and sound to the same action. Keep ordinary confirmations brief and reserve spectacle for rare consequences.

## Acceptance in play

1. **Compare under control.** Test one signature action and a meaningful variation under matched conditions. Compare every promised distinction through the same process. In a single-role game change a surface, speed, load, state or outcome. At the first finished interaction also prove one everyday action before expanding. Repeat on the packaged build at normal speed.
2. **Listen before explaining.** Give a fresh reviewer a goal and the game’s normal onboarding. Leave controls under test for them to discover. Withhold intended adjectives, solution and team conclusions. Ask what felt different, what gave it away, what they did differently next and where they stopped believing the scene. Observe actual input and outcome. Then reveal the brief and check every promise. Follow up on the weakest moment. If independent play is unavailable, do a separate player-perspective pass and disclose the limitation.
3. **Test life and repeat use.** Inspect the quiet response and aftermath. Repeat a frequent interaction in succession, interrupt and resume, and try an invalid input. Exercise remapped controls, reduced motion, sound off and the most demanding relevant device or frame rate. Check focus, prompt accuracy, cue alternatives, camera comfort, lost inputs and accidental repeats. Preserve purposeful commitment. Remove avoidable delay, repetitive explanation and unnecessary menu trips. For example, let a player skip a familiar handoff, keep their selection and resume with the right item in hand. Verify the reward and cost still resolve exactly once.
4. **Decide.** A promised distinction must survive real play. Require an observable response, a coherent consequence and an understandable return of control. If an action feels interchangeable, the world contradicts the player's action or repeated use becomes a chore, leave the review open. Repair the cause, replay the same route and check neighboring actions. A clip supports visual and audible observations. Judge control through input in the running build and report exactly who or what played.

Save the [release evidence](quality-cycles.md#real-time-release-evidence). Count neither a separate test nor a new review note as an improvement cycle. An unresolved failure blocks a finished claim even after all other checks pass.

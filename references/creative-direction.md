# Creative direction and production decisions

## Write the shortest brief that rules out a bad game

Use the game's existing design file or a concise working note. Resolve these fields yourself from the request and available context. This is an internal tool, never an upfront questionnaire.

| Decision | What goes in the brief |
|---|---|
| Promise | Who the player is, the feeling to create, a distinctive action, a cost or constraint, and a visible consequence. State the genre and audience. |
| Game feel | Define [how it feels to inhabit the world](immersion.md). Name a matched contrast, a small everyday action, a response that continues when the player looks away and a repeated task that must remain pleasant. |
| Player view | Platform, controls, camera distance, movement model, target aspect ratios, feedback for the central action. |
| Journey | Opening image and first meaningful input, escalating decisions, payoff, failure or recovery and reason to play again. Estimate session length and how to check it. |
| Story, when relevant | Use [story and voice direction](story-and-voice.md). What does the player understand, what do they care about and which action changes the outcome? Set a sustainable scope for spoken scenes before recording. |
| Direction | Two or three unifying art rules, a palette and shape vocabulary, primary sounds, reference images and one thing to avoid. |
| Interface | What must this player notice, decide and do, at what speed and on which device? Pick a detail from this world that can carry useful information. Identify a layout habit from other games that would hurt here. Use [interface direction](interface-direction.md). |
| Production | Engine, target device, performance budget, must-have features and concrete content inventory. Name optional cuts. Identify the hardest integration risk. |
| Evidence | For each promise, define what the player must be able to do, what must change and how to observe it in the release. |

Turn vague polish goals into observable moments. For a courier game, describe banking a loaded glider around a cliff, losing altitude under weight and seeing a safe updraft through the wing. This gives camera, animation, input, world art, sound and scoring a shared target.

## Decide scope before multiplying work

Convert specific player feedback into repeatable acceptance tests. Record the situation, what felt wrong, intended player decision or emotion, visible and audible response, and what must persist afterward. Preserve strengths the player names. Apply genre-specific preferences where they fit. For a [party adventure](party-rpg.md), a helpful first test is whether the player can tell which ally needs help and give that one person an order without stopping the action.

Read an entire playtest before choosing changes. Separate observed failures, successful moments to protect and tentative suggestions. A later hands-on judgment may qualify a first impression. Trace the reviewed build and any later fixes. If a feature exists but the player missed it, reproduce the discovery problem on a clean profile. Repair it where the need first arises. Replay that route and its neighboring cases before expanding scope.

Choose one ordinary interaction, one high-pressure decision and one quiet moment that should reward attention. Direct each as an uninterrupted sequence from approach through consequence. Establish the quality of these moments before filling out content. A polished menu, illustrated portrait or dramatic title cannot compensate for a missing performance in play.

- Pick one signature interaction with multiple uses. Design an opening that teaches it, a complication that changes the best choice and a payoff that combines lessons. A sandbox may deliver a satisfying self-chosen milestone. A competitive game needs a complete match and rematch.
- For ambitious briefs, prioritize the named features and quality of the whole journey. Reduce unrelated biomes, cosmetic variants and redundant encounters first. A miniature single-room demo does not satisfy a campaign request. Do not silently drop requirements.
- Identify the asset most likely to expose a pipeline failure. A rider mounting a moving animal tests more than a static prop. A puzzle tile that must work against several backgrounds can be the right 2D asset.
- Use the production log as a compact table of promises, current status, build and evidence. Mark a feature complete when its in-game consequence is demonstrated. Preserve one runnable version and a reproducible next step. Avoid generating a backlog that consumes the implementation run.

## Direct the team

Before delegating implementation, open the finished-game concept and share its path and camera setup with every implementation contributor. Give each the same brief and reference board. Assign concrete deliverables with ownership, inputs, output format and one visible acceptance test. Agree on units, pivots, camera, frame rate, action names and timing markers before parallel work. Integration owns the scene, shared interfaces and single [cycle log](quality-cycles.md). Give a fresh reviewer a goal and the game’s normal onboarding for the first attempt. Share the brief after their observations to check conformance.

Example for a moving deck encounter. Gameplay owns deck-relative velocity, contact and fall recovery. Art owns rail profile, prop anchors and readable edge wear. Audio and VFX subscribe to the same landing event. Integration tests a turn and jump as the deck pitches. Review whether depth cues and foot contact still sell the movement.

## Give each reference a specific job

Separate how the game **looks and moves** from how it **plays**. Use separate references when available. A single reference or the user's brief can inform both. Do not wait for a second example. Extract principles and produce original designs.

| Study | Observe | Prove in the new game |
|---|---|---|
| Art and motion | Body-to-screen ratio, silhouettes, pose spacing, contact holds, direction changes, secondary motion and when effects clear | Read the move at play size with the effects hidden, then restore them and check target visibility. |
| Mechanics | Input choices, spacing, commitment, counterplay, costs, chaining, rewards and recovery | Use real controls to demonstrate distinct outcomes for a good read, a mistimed attempt and an alternative tactic. |

Watch the overall sequence and sample a single action closely. Label hidden rules, exact hit timing, creation tools and production-time claims as reported or inferred unless verified. If a stylish pose and the fair response window conflict, keep the response window and adjust the pose spacing.

The lead owns intent and acceptance. Combat design owns the move table and progression. Animation owns the rig and pose curves. Share the same coordinate convention, named sockets, simulation clock and event markers. These are responsibilities, independent of model or provider.

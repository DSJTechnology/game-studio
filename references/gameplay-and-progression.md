# Gameplay, progression and content

## Build a runnable path after inspecting the player-view concept

Wire boot, input, a controllable character or cursor, one goal, a consequence and a fast reset. Temporary shapes and collision proxies are fine in the internal blockout. Keep code for simulation, presentation and saved state separable so production art can replace proxies without changing the rules. Verify the normal entry point frequently.

For each central action write a compact contract. Record input, conditions, cost, timing, target, result, presentation event and recovery. Make the real rule authoritative. Damage, healing, movement, reward grants and resource spending must happen exactly once, including interrupted actions and repeated inputs. Instrument outcomes in development builds without shipping debug controls.

For action combat read [combat design](combat-design.md) while designing the first exchange. Define moves and their tactical interactions before multiplying clips or building a skill tree. Use a responsive target that can punish mistakes. A showcase of attacks on a passive dummy cannot establish a game loop.

## Prove fast movement and contact

For games built around speed, describe one maneuver, what the player must see before committing and the consequence of getting it wrong. Play the maneuver at full speed early. For a downhill run, test braking into a blind corner, passing a vehicle with a narrow gap and losing control. Move the warning cue far enough ahead to allow a decision. Judge it with the chase camera, scenery, HUD and effects active.

For real-time physics, let one simulation own each body's movement and each gameplay outcome. Use the engine's fixed physics step or a fixed-step accumulator. Sample input without losing brief presses, consume one-shot actions once per press and interpolate visuals between simulation states. Bound catch-up work. After a solo pause, reset stale elapsed time and input. After an online interruption, resynchronize with the authority.

If relative speed × seconds per tick approaches the width of a collision feature, test for missed contacts. Try a swept shape query or continuous collision detection on the fast mover. A sweep against a frozen rival can miss a crossing. Account for both trajectories over the same tick and resolve the earliest valid hit. Check how the engine handles rotation, sensors and dynamic targets. Merge raw contacts into one consequence per intended hit, preserving deliberate multi-hit rules.

Replay a hit and a close miss using the same tick-indexed inputs and seed at different render schedules, for example 30, 60 and 120 Hz. Keep physics frequency and simulated duration fixed. Compare contact events, score or damage and end positions within game-specific tolerances. Include a frame hitch and restart. Verify a real playthrough separately.

## Design three nested loops

| Scale | Question | Example for a wind-powered racer |
|---|---|---|
| Moment | What decision is the player making now? | Cut close to turbulence to gain lift or stay stable. |
| Encounter | How does the situation change? | Use stored lift to cross a gap while another racer contests the safe line. |
| Session | Why continue or return? | A new sail changes turning and drag. A different route rewards mastery of that trade. |

Design the climax first, then introduce skills individually and recombine them. **Change the decision** through spatial layout, timing, resources, enemy intent, visibility, puzzle rules or social interaction. Higher health or faster timers alone rarely create variety. Place quiet space around difficult choices and make recovery shorter than learning the next attempt.

## Complete the flow

- Draw the route using actual game states. Include start or continue, learn by doing, escalation, reward selection, return to play, ending or match results, restart and exit. Account for back navigation, interrupted loading, pause, focus loss and returning to the menu.
- Teach inputs just before use. Show the effect of the player's first decision. Let returning players skip explanations. Reveal advanced UI when it becomes actionable.
- Make upgrades change viable tactics. Test a baseline run against two contrasting choices. Compare what the player does, opportunity costs and outcomes. Tune sources and sinks from earned rewards. Check for dead ends, infinite grants, compulsory upgrades and grind.
- Follow the first and final important win into its payoff. Give the player time to register what changed before a cut, credits or travel. In gear-driven games follow [loot and loadouts](items-and-loadouts.md) through discovery, actual use and a return from save. In other genres verify the intended payoff, such as a changed world, solved puzzle, result or replay choice.
- Give opponents intentions the camera can communicate. Show preparation, active danger, safe windows and recovery. Test attack overlap, navigation, pursuit limits, unreachable targets, loss of sight and outnumbered situations. For puzzles, prove each layout solvable from its start, handle deadlocks and offer appropriate undo or reset.
- For procedural content, record seeds and verify reachable starts, goals, rewards and exits across samples. Keep a known playable fallback if generation fails. For authored levels, build a small table of new decisions, learned skills, optional challenges and exit conditions.
- Persist the appropriate progression, settings and best results. Keep campaign saves separate from run state and test profiles. Use the project's version and recovery conventions. Verify restarting after a reward, during a transition and after defeat without duplication, loss or unintended resets.

## Challenge and fairness review

Play once without useful input, once with the simplest repeated action and once using the intended strategy. An active game that wins itself or rewards mashing over the central skill needs tuning. In an idle or cozy game evaluate meaningful planning and agency instead. Check whether the player can tell **what happened, what caused it and what to try next**.

Measure time to first control, first interesting decision, progress milestones, loss-to-retry and total session length. Compare with the intended pace. Avoid padding duration with repetitive work.

Useful production examples include [Santa Monica's evolving encounters](https://sms.playstation.com/stories/sparring-with-tyr) and [Housemarque's approach to readable boss phases](https://blog.playstation.com/2026/10/23/saros-creating-the-epic-overlords-of-carcosa).

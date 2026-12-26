---
name: game-combat
description: "Design, implement, tune or review game combat rules, opponent behavior, readable threats, movesets, action timing, encounter difficulty and RPG build tradeoffs. Use for hit resolution, counters, resource pressure or balance. Leave motion and sound production to their specialists."
---

# Game Combat

Work directly on the requested exchange, system or defect, or deliver the assigned phase to `$game-studio`. Inspect project instructions, controls, camera, scale, simulation clock, current encounter and progression data. Preserve the engine, saves and intended difficulty. Keep design or review requests scoped to those outputs.

Before coding new gameplay, inspect the lead's shared player-camera concept. Reuse the existing target on continuation. When developing independently without one, create, save and inspect that view first. Make reversible tuning decisions within scope. Use original or cleared material and record credits. Avoid new spending and publication.

## Give the player a decision

Define what draws the player in, what punishes overcommitment and how they recover. Give each opponent a goal, target rule, preferred range, recognizable warning, commitment and exploitable recovery. Show the source, victim and danger area early enough to act. Combine opponents only after testing a viable answer to overlapping threats.

Record each move's input, legal targets, cost and spend point, startup, active windows, reach, movement, recovery, interrupts, cancels and hit, guard or miss outcomes. Use simulation ticks or turn phases. Share named events with Animation for posing and motion and Audio for production sound.

Resolve each strike once per target per action instance. Identify deliberate repeat hits separately. Sweep fast attacks between positions. Bound queued inputs and clear pending hits and warnings on cancellation. Test boundary ticks and uneven rendering against visible contact.

For example, at 60 ticks per second a lancer raises a spear at tick 0, stops tracking at tick 20 and strikes on ticks 40 through 43. A sidestep takes eight ticks to clear the lane. Starting on tick 31 should escape by tick 39. Starting on tick 33 should get hit. Verify both with real input, then interrupt before release and check for delayed damage. Tune the warning until a fresh player can predict the danger at normal speed with sound off.

## Compare viable strategies

For RPG balance, earn contrasting builds at equal progression. Replay a shared encounter from separate saves. Compare time to win, resources spent, damage taken and the decisions each build changes. Try repeated use of the strongest move and a plausible low-resource route. Check affordability, prerequisites and effects after reload. Retune a dominant option's opportunity cost and replay.

Return the requested rules, patch or findings to the user or lead with build, reproduction inputs, before and after evidence where available, and open gaps. Separate simulated results from observed play. The lead integrates.

Optional paths resolve from `$game-studio` when available or supplied by the lead. Use `references/combat-design.md` for contact tests and `references/party-rpg.md` for support combat. Neither is required standalone.

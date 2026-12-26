# Run one integrated production

The lead keeps the playable branch, shared scene, input map, save format, common event definitions and release log. Use the project's existing notes and files. A small team can coordinate in a few lines. A specialist may be a separate agent or a pass by the same agent.

## Decide who acts when

1. **Design together before coding.** Pick the hardest moment players will repeat. Identify the decision and what a player should see, hear and feel before, during and after it. Include the specialists whose decisions constrain this moment. Story can define the stakes while combat defines a counter, characters checks reach, animation plans the pose, environments reserves a sightline and audio identifies a warning. Review-only requests can end with findings.
2. **Share one reference.** Inspect the required player-view concept before any game code. Give each contributor the goal, build and launch path, reference, platform and performance target, world scale, camera, timing units, ownership boundaries, permitted asset sources and test route. Supply the chosen specialist's exact skill path and the coordinator directory for shared resources. Avoid duplicate concept generation.
3. **Build in dependency order.** Prove a runnable start, action, result and retry. Let independent contributors own disjoint files. For a shared binary map, prefab, rig or timeline, pick one editor. Exchange separate assets or change requests. Keep the lead on the playable loop while other work proceeds. A worker with a missing dependency can test its own side against a small fixture, clearly labeled.
4. **Integrate one finished interaction.** Settle ownership of the actual result before wiring presentation. Integrate the real actor, setting, action, consequences and live feedback. Check one success, one failure or interruption and a second attempt from normal player input. Review in the final camera with HUD and sound. Resolve discrepancies in the earliest system responsible and retest the affected consumers. Keep building to the requested finish.
5. **Review together.** Collect changes, evidence and residual risks from each contributor. Require a fresh first attempt with no coaching when possible. Let the reviewer encounter consequences before sharing intended answers. Use one [cycle log](quality-cycles.md) and run [release checks](playtesting-and-release.md) on the assembled build. A component test alone never verifies the full interaction.

## Example of a shared moment

A rescue worker can cut a trapped creature free during a fight. On a clean release the creature returns later to hold a gate. Keep this example optional.

| Owner | Agreement before integration | Evidence to bring back |
|---|---|---|
| Lead | Own input, interaction identity, authoritative state transition, save and retry. | Repeated input, interruption and reload cannot duplicate the release. |
| Story | Define who sees the rescue and how they learn about it. Specify the return with and without rescue. | The same gate on both routes, including a missing witness. |
| Characters | Publish proportions, grip and buckle locations on the evaluated rig. | Hand and strap still meet in the final outfit. |
| Animation | Reach, grasp, pull and settle around the agreed release moment. Respect interruption. | Camera and pose show when the creature can move. |
| Combat | Define which attacks interrupt the action and when escape becomes safe. | An attack just before and after commitment produces the intended difference. |
| Environments | Keep the incoming threat, working hand and escape path visible together. | Play from a slope and beside a wall with the final lighting. |
| Audio | Bind tension, release and interruption cues to valid events. Preserve the attack warning. | Listen through both routes and a retry without stacked or stale sounds. |

Use the project's event system. One action instance has one authoritative outcome. Emit context such as actor, target, event time, position and material only where consumed. An animation, subtitle, collision callback or replicated event must not apply a second reward. If the buckle moves, retest grip, reach, framing and sound position. If timing changes, retest interruption, pose, warnings and saved outcome.

## Close the loop

Ask for a short handoff with the changed paths, build or revision, assumptions shared with other disciplines, reproduction inputs, observed result, evidence location and gaps. For an untested change, report what still needs a real build. When two contributions disagree, reproduce the problem on the integrated route and assign the correction to one owner. Return the final result to the user once. Avoid six competing delivery summaries.

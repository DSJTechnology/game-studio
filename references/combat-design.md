# Design a moveset around decisions

Use for games with action combat. For a targeted animation task, preserve the game's existing rules. Introduce skill trees only when the brief or existing progression calls for them.

## Prove an exchange before filling the roster

For [healers and party support](party-rpg.md#give-casting-weight-and-mana-a-purpose), test the decision to commit, move or interrupt while protecting another character. Match the gameplay consequence to the release or impact frame. Playing a gesture after an instant rule change cannot establish a cast time.

Start from the player's tactical problem. What makes them approach, wait, evade, interrupt or commit? Give each move a job, an opportunity cost and an answer. Show the opponent's intent before its effect. Set the camera distance and actual reach early. Build an opponent that threatens, reacts, punishes an obvious mistake and can be defeated. Give the player a route back from failure.

Write one compact table in the game's existing data or design notes. Share it with gameplay, animation, VFX and audio. Record input and conditions, cost, startup, active interval(s), recovery, movement and reach, hit/block/miss results, interrupts, cancel or chaining windows and resource timing. Mark intentionally impossible outcomes. Use named clips, markers and sockets so the rig and rules can change together.

Example for an original staff fighter at 60 simulation ticks per second. Intervals include the first tick and exclude the last. The numbers are illustrative. Tune against actual enemy cues and player input.

| Action | Commitment and active window | Payoff and counterplay |
|---|---|---|
| Probe | Tap. Plant feet, strike on [5,8), free at 16. | A clean tip hit grants one charge and opens step on [9,13). Guard or miss gives no charge and keeps normal recovery. |
| Step | Direction plus evade. Travel one body length over 12 ticks. Evade on [3,7), free at 17. | Crosses a narrow attack. An early step ends before a delayed sweep. Walls block travel. |
| Break | Hold then release with a charge. Spend once at tick 6, advance half a body length and strike on [15,19), free at 37. | Staggers a guard. The enemy can interrupt the windup or punish a miss. Cancel before spending leaves the charge intact. |

Use the table to stage an encounter that rewards probing, then one where using Break immediately is risky. Review whether the follow-up adds a decision. Cut redundant moves before adding more effects.

## Link pose to consequence

- Resolve inputs on the simulation clock. Sample animation against the same action time, including holds, speed changes, hit stops and cancels. A held drawing may sell weight on any swing. Trigger impact pauses only on confirmed contact so misses remain punishable. Keep the accepted input buffer bounded. A held button should repeat only by design.
- Use the same root path, facing, grip and weapon arc for choreography and intentional gameplay volumes. Author forgiving hit and hurt regions in gameplay space. A sprite's opaque bounds, trail, decorative afterimage or a held pose do not define a new damage event. A projectile needs an explicit spawn event, travel and lifetime.
- Test fast swings and dashes for skipped contacts. Advance each simulation step or sweep between successive transforms. Resolve a single strike once per target per action instance. For intentional multi-hits give each permitted window its own identifier or reset rule. Clear stale events on interruption and restart.
- Review a development overlay with origin, aim, attack region, vulnerable region and current window. Capture the same exchange cleanly. Step through the last windup tick, first and last active tick and first recovery tick. Check both facings, edge of reach, a miss past the target, a blocked hit and an interrupted move. Retest with uneven rendering. Authoritative results should agree.

## Show what the player is dodging

For a dangerous attack, connect an identifiable source to its intended victim, windup, area, actual strike and aftermath. A ring can show the footprint and remaining time. Show the thing that will hit there. A suspended weight swings into view, its shadow tightens, the chain strains and the impact throws dust from the marked ground. Aim the camera and time the sound so the player can still see the safe exit. In abstract combat use a consistent visual cause the player can recognize.

Play the same attack four ways where applicable. Take the hit, leave at the last safe moment, interrupt the cast and redirect or lose the target. Match actual damage, animation, warnings and impact position on each path. A cancelled attack must lose its warning and pending hit. Recheck with crowded nameplates, near a wall, and with reduced effects and sound off. Have a reviewer predict what will hit whom before it resolves. Investigate a correct dodge made for the wrong reason.

## Progression and release

When a skill tree fits, connect each node to a real change in the move table. For example one branch could allow redirection on a successful probe and another could reward timing a step through danger. Give nodes stable identities, prerequisites, costs and any exclusions. Verify reachability, affordability from earned rewards, and that the intended ending works without a lucky build. Check for cycles, unavailable choices and repeated spending.

Earn contrasting branches through play. Repeat a shared encounter on separate saves and describe how spacing, timing or risk changes. Reload and verify each effect occurs exactly once. Recheck any changed animation markers or hit regions. Finish the requested journey through rewards, loss, retry, ending and replay. A polished moveset is one production milestone.

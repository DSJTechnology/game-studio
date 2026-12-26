# Autonomous improvement cycles

Apply to new games and substantial whole-game overhauls. A small game still gets the full process. Respect a narrower assignment, a user-specified prototype or an explicit change in scope. Never silently reclassify a full game as a prototype.

## Before implementation

Plan a **full production day, normally 4–8 active hours**, for a complete game. Start the work log with the brief. Use the first portion to establish the target, playable foundation and hardest interaction. Reserve the majority for art and motion production, deepening decisions, building the entire journey, live sound, repeated normal-speed play and final corrections. This is an allocation for real work. Never delay delivery by sleeping, generating filler or padding the clock. Honor explicit time limits and keep production resumable across session boundaries.

Before building, identify the three highest risks to the experience. Write a specific failure test for each, grounded in the player's feedback or reference. For instance, a hallway full of idle actors facing the player fails a lively-hub brief even if all vendors work. Enter the scene without any input and watch a work routine, then interrupt it, complete a conversation and verify the actor resumes work. A successful script that opens the vendor menu tells you very little about this risk.

1. Set the brief, [compare two interface designs](interface-direction.md#compare-two-directions-before-code) and save the [player-camera concept](concept-art.md) **before any contributor writes game code**. Open and inspect the image. Share its path, intended shot and observable quality targets. Record a repeatable route, camera, viewport, HUD and action for comparison. Keep the original benchmark.
2. After that, implement the foundation and prepare art in parallel. Prove the central action through actual input, a readable consequence, success or setback and retry. Include the real camera and promised multiplayer interactions. Compare [game feel](immersion.md) from first play and prove the contrast, everyday action and pressure response before scaling.
3. **Cycle zero** is the first runnable, played foundation. Save its build identifier, launch instructions, gameplay screenshot and outstanding gaps. For an overhaul, use the existing playable build after reproducing its behavior, or first restore a playable foundation. Previous work and setup earn no cycles. Start improving immediately. Get one representative asset to finished quality in play before expanding the library.

## Run at least ten meaningful cycles after baseline

Use each integrated result as the starting point for the next. Reprioritize from play. Keep the first playable narrow enough to expose weaknesses early. After the full content exists, repeat the whole journey and spend dedicated cycles on the weakest interaction, hardest-to-read moment and least convincing performance. Do this even if ten cycles were already logged during production. Never split one fix into smaller edits to reach a count.

1. **Launch and play.** Launch the current build, drive normal inputs through a reproducible situation and capture the actual view. Open the screenshot. Inspect movement at speed and listen where relevant. Compare with the original target and the prior result. Record the most consequential weakness.
2. **Improve.** Predict a change the player can see, hear, feel or rely on. Implement a substantial fix to its cause, integrate it and rebuild. Rework or replace a weak model, control scheme, encounter or system when small adjustments stop helping. Protect the working build and all requested features.
3. **Replay and compare.** Relaunch and repeat the situation at the same settings. Capture and open the after screenshot. Compare concept, before and after side by side. Explain the visible difference, remaining gap and actual outcome. For sound, timing, AI, save integrity or performance, add an appropriate recording, event trace or measured result. A still cannot prove those changes.
4. **Check for regressions.** Exercise the adjacent state most likely to break and a previously working path. Check failure and recovery where relevant. Fix regressions and replay. Reject changes that only shift the defect elsewhere.
5. **Record and continue.** Record the evidence while it is fresh. Count one cycle only after keeping a distinct, substantial improvement, verifying its effect and clearing regressions. Update the next action and move straight to it.

Count integrated changes, never commits, launches, review perspectives, parallel work items or quality categories. One build addressing four areas can earn one cycle. Repeated tests, trivial tweaks, routine feature assembly, reverted attempts, test-only changes and incomplete checks earn zero. Preserve failed experiments as notes. When evidence is missing, restore the test route or leave the cycle unverified. Never invent play, image inspection, timing or outcomes.

## Critique at every major milestone

At concept, first playable, finished asset in play, content completion and release candidate, review from four perspectives. Revisit these after a major rebuild. Record the strongest finding from each and act on the most important issue immediately. Use a fresh reviewer for significant milestones when available.

- **Game director.** Does the experience deliver the promised fantasy? Which sequence still feels unfinished or repetitive?
- **Technical artist.** Where do silhouette, scale, anatomy, light, materials or motion break the visual illusion?
- **Gameplay engineer.** Which interaction becomes unreliable under stress, at an edge case or after interruption?
- **Critical player.** What feels amateur, confusing, unfair or slow? What would most improve the next minute of play?

## Cover every applicable pass

Track coverage separately from the cycle count. Give each applicable area a focused review with an observed outcome and evidence. Explain genuine exclusions according to the genre. A missing requested feature or untested area remains open.

**Game feel and quality of life apply to every genre.** Judge the integrated experience using [acceptance in play](immersion.md#acceptance-in-play) and record it in `production.feel` below. Individual animation, sound and interface passes cannot substitute for this review.

| Area | Decision to verify in play |
|---|---|
| Character design and anatomy | Apply the [character performance check](character-scenes.md) at both play and conversation distance. Reject blocky or toy-like stand-ins, even custom-made ones, unless intentionally requested. |
| Geometry, textures and materials | Match the target under neutral and game lighting. Repair UVs, scale, surface response or weak detail. Remove visible placeholders. |
| Lighting, shadows and atmosphere | Check depth, contact, contrast and hazard visibility at lighting extremes. |
| Environment and world building | Walk routes, look back and search for empty zones, repetition, mismatched scenery or unclear landmarks. |
| Animation and movement | Inspect starts, turns, transitions, interruptions, planted contact, hand use and weight transfer. Verify noncombat gestures, listener reactions and return to routine in context. |
| Physics and collision | Repeat near misses, fast contacts and awkward boundaries at different frame rates. |
| Controls and combat | Test action latency, aiming, camera obstruction, readability and recovery under pressure. |
| Enemy behavior | Try alternate tactics, idling, baiting and breaking line of sight. Check counterplay and navigation. |
| Interface and feedback | Run the [interface tests](interface-direction.md#test-the-design-in-play). Verify world fit, first use, menu flow, settings, input prompts and peak-action legibility at target size. Identify targets and simultaneous statuses before consulting telemetry. |
| Sound and immersion | Listen to repeated actions and the busiest live mix. Identify important impacts, spatial direction, synchronization and masking from the game camera. |
| Balance and progression | Compare strategies, difficulty, reward value, pacing, failure recovery and reasons to replay. |
| Performance | Measure loading, frame times and memory along the same representative and peak routes. |
| Bugs and edge cases | Test restarts, interrupted saves, focus loss, repeated inputs and session recovery where relevant. |

## Keep evidence and a resumable log

Keep the review folder outside shipped content. Use a fresh folder for a new production and reopen it when resuming. Initialize the bundled log once. An existing project log with equivalent records can serve the same purpose. Avoid duplicate bookkeeping.

New logs record the suite release in `studio_version` at initialization. The numeric `version` identifies the review format. Keep the initial release unchanged when resuming and record any mid-project upgrade in `milestones`. Leave the release unknown on historical logs without evidence.

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
$tool = Join-Path $studio 'scripts/review_cycles.py'
python -B $tool ./review/log.json --init
```

Version 4 includes `core`, `contrast`, `everyday`, `pressure` and `payoff` in every production. Add `--scene impact` for featured heavy impacts and `--scene stealth` for stealth. Add `--scene character`, `--scene dialogue`, `--scene hub`, `--scene party` and `--scene loadout` as applicable. Use `--party-rpg` for the full companion RPG profile with all five added. Combine flags as needed. Select coverage from the brief. Add new applicable scenes when the scope grows.

For a [playable armed hero](human-performance.md) with all six supported actions, initialize with `--armed-hero`. It combines with `--party-rpg` and `--scene character`. Keep `production.armed_hero` true and set `production.hero_actor` to the named playable character. Each of the six scenes below needs the same `actor`, its actual `control`, the usual clip and observations, and the indicated details. Give each a distinct non-overlapping interval within a recording. If only some actions exist, cover the supported ones in `character` and `impact` without enabling this full profile.

Match the game's equivalents. A slow sneak and a run can cover the two gaits, automatic readiness can cover guard and an interrupted stagger can show incoming damage. Use `--scene stealth` only when play actually involves concealment or detection. When resuming an armed game with an earlier log, merge the two production flags and six scene entries from a separate fresh template, preserving the original suite version. Log the upgrade and collect the missing footage.

| Player scene | Evidence to record |
|---|---|
| `hero_walk` and `hero_jog` | Separate clips or ranges for each gait, with `footwork` and `carry`. Verify which input reached which gait. |
| `hero_guard` | Show `transition` from travel into readiness. |
| `hero_hit` | Show `contact` from the player's side and `recovery`. |
| `hero_miss` | Show `follow_through` without a target and `recovery`. |
| `hero_hurt` | Show `damage` to the playable actor and `recovery` through the next input. |

Review the recording and input trace together. The tool checks actor labels, ranges and fields. It cannot infer the actor on screen, verify the input or judge weight.

Older logs remain readable for historical review. For resumed work, merge missing fields from a separate fresh template, including `interface`, `production.feel`, `production.profile`, the required scene list and each scene's fields. Keep existing additional scenes. Set `version` to 4. Preserve the original baseline, cycles, work times and real observations. Reopen unsupported or stale claims until replay. Never reinitialize over the existing log.

Fill `interface.choice` and `interface.alternative` with relative image paths for the [two design studies](interface-direction.md#compare-two-directions-before-code). Explain the player decision and tradeoff in `interface.decision`. At release save the same moment from the packaged game in `interface.in_play` and another screen or feedback state in `interface.secondary`. Use four distinct images. The chosen image can double as `concept` and the in-game image as `final`. In `interface.review` describe the comparison with unrelated games, what a fresh player could infer and the retest. Keep the interface section for full productions. Earlier logs still open without it. When resuming one, copy the empty section from a fresh template and label any later studies honestly.

Fill the top-level fields as evidence becomes available. Use a unique local build label for each integrated version. In `benchmark` record the reference shot and intended cues. Add dated text entries to the `milestones` string for critiques and abandoned experiments. Use `next` for the current build, working launch command, blockers and next test. Append one object per cycle to `cycles`. Keep pending work unverified until tested. If a change is discarded, move its history to the notes and retain its evidence. Never archive an unresolved requirement as a discarded attempt.

Example format only. Replace with actual observations.

```json
{
  "build": "play-03",
  "issue": "The sail hides the landing marker while banking.",
  "playtest": "From pier two, bank left at full speed into the first gate.",
  "before": "03/before.png",
  "change": "Shift the chase camera with bank angle and limit sail occlusion.",
  "after": "03/after.png",
  "comparison": "The marker stays above the wing through the turn as in the concept. The gate remains visible on approach.",
  "regression": "Repeated the right turn and respawn. Aim stayed aligned and the camera cleared the pier.",
  "proof": "03/turn.mp4",
  "verified": true
}
```

Use distinct capture files relative to the log folder. Images can be PNG, JPEG or WebP. The optional `proof` file can also be an audio or video clip, trace or measurement file. If a new after image is byte-identical to an earlier frame, supply distinct evidence of that cycle's improvement. Only mark a cycle verified after doing the work. Fill `passes` with results and evidence references or reasons for exclusions. Record the actual release build and route in `release_test`, outstanding risks in `remaining`, and a fresh matching gameplay capture in `final`.

## Real-time release evidence

Keep `production.work` current. The tool initializes the first start time. Record the actual end, result and subsequent intervals as work proceeds. Use ISO 8601 with a time zone, for example the output of `[DateTimeOffset]::UtcNow.ToString('o')` in PowerShell. Split out inactive gaps and interruptions. Count overlapping contributors once. Close the final interval through the last completed review. Never present wall time as measured activity or reconstruct missing time from estimates.

Fill `production.build` with the packaged version. In `player_test` record the route, cues used to decide and the outcome of the [player-facing test](playtesting-and-release.md#play-with-the-players-information). In `critique` identify the reviewer and their most serious objection. In `retest` explain what changed and what the replay showed. Record open issues in `remaining`.

Use `production.feel` for the [integrated review](immersion.md#acceptance-in-play).

- `intent` records the player experience and testable difference chosen at design time.
- `comparison` records who or what played, what they noticed before hearing the intended contrast and how the next decision or input changed. Include the matched conditions and measured timing or outcomes. Cover every defining promise, citing additional moments as needed.
- `world` describes what happened during an ordinary action, what continued without input and what the player found on returning.
- `comfort` reports repeated use, cancellation or interruption, recovery, accessibility settings and any correction tested.
- Set `verified` to `true` only after real input in the packaged game, review of the required scenes and successful retests. Leave it false for unresolved issues. Disclose any self-review and automation.

For each required scene, keep uninterrupted footage from the packaged game with default camera, HUD and **live sound effects**. Watch and listen at regular speed. Write a relative `clip` path (MP4, MOV or WebM), numeric `at` and `through` in seconds, and specific `seen` and `heard` observations. Start before the action and end after its visible outcome. For example `at` 4.1 and `through` 12.7 can span a command, approach, contact and recovery. One recording can cover several scenes at distinct starting frames. Cite additional clips or timestamps in the observation for later consequences or alternate attempts. Repeat affected scenes after fixes. Set `verified` to true only after inspection.

Use `mix` value `live`. Reserve `intentional-silence` and `silence_reason` for a deliberately silent brief. Text dialogue can still have live ambience and effects. Missing effects or failed capture remain unresolved.

For `core`, `contrast`, `everyday`, `pressure`, `impact` and `stealth`, use `control` to describe the actual input, first response, commitment and observed next legal action or recovery. Complete the scene-specific fields below. A pass describes what the reviewer observed. A plan, the intended result or an assertion that the feature exists is insufficient.

| Scene | Inspect in a continuous take |
|---|---|
| core | A signature action through input, consequence and return of control. |
| contrast | Repeat that action on the same route with a different role, tool, load, surface, state or outcome. Show how the next decision changes. |
| everyday | Use the ordinary interaction most likely to feel hollow. In a party adventure rest and consume supplies. Record `interrupt_retry` with the interruption, successful retry and actual resource changes. For an abstract game use board handling. |
| pressure | A demanding moment with overlapping cues, or the most complex quiet choice. In `readability` describe what the reviewer could predict beforehand. In `resolution` show the cause, outcome and recovery. |
| payoff | Capture a meaningful late victory or completion. Record `reward` and `follow_through` from discovery through actual use and return or replay. Include the final boss drop and equipment or reload check in a loot game. A puzzle can show the solved state and next choice. |
| impact | Show commitment, contact versus miss, the recipient or material response and the next aimed or timed action. |
| stealth | Enter, move past an observer, risk detection, break cover and restore ordinary play. |
| character | In `movement` show full-body locomotion through a turn, jump and landing where supported. Describe weight transfer and what identifies the performer across actions. In `reaction` check contact, hit, defeat or appropriate response. Include close acting and gameplay views. |
| dialogue | Approach, uninterrupted exchange, choice, consequence and departure. In `understanding` record what the reviewer expected and which earlier action made the later behavior make sense. In `delivery` assess listener, gesture, voice continuity or staged text. Cite the return and changed history where supported. Set `unskipped` true only for a fully reviewed exchange. Test skip and instant text separately. |
| hub | Observe independent activity, interrupt and return. Record `services` with a useful world interaction and route back. Include rest and a roster swap if supported. |
| party | Capture a single-actor command through its actual result. Record `execution` including recipient and target, and `autonomy` for what others did. Acknowledgment alone fails. |
| loadout | Record `discover` for how the player found the change without coaching. In `change` describe an invalid or cancelled attempt, successful assignment, rebind where supported and actual use after reload. |

```powershell
python -B $tool ./review/log.json --release --report review.html
```

Omit `--report` to check progress. Use a new HTML filename next to the log for partial or full work. Use `--release` for new handoffs. Omit it to read earlier logs. A nonzero exit flags missing records or invalid input. The helper checks that submitted ranges contain changing frames and the clip has nonzero audio where required. Even noise can pass. Inspect the actions, speech, cue clarity, timing and follow-through yourself. The tool cannot infer the genre, validate a subjective judgment or confirm what a player understood. Keep the entire review folder together. If tooling fails, repair it or deliver equivalent inspectable evidence.

## Completion and interruptions

**Challenge an early finish.** Before calling a full game finished under four logged hours, presume something important was missed. Give a fresh reviewer a goal and normal in-game onboarding for their first attempt. Then share the original benchmark and brief without your conclusions. Ask which scene still looks like a prototype, what the player cannot infer and which interaction feels hollow. Reopen production on the strongest finding. Spend the available time rebuilding, then replay and compare. Repeat while any material opportunity remains. In `production.early_review` record the objection, work done after the first release candidate, evidence of the replay and why further work now has low player value. If no independent worker is available, perform a separate critical-player pass and disclose it. A short run, passing tests, ten entries or a clean console alone never justify release.

After ten verified cycles, keep going while a significant defect, missed promise, visual gap or valuable improvement remains. Revisit the worst moment identified by the final critique. Describe why remaining changes would offer little player benefit relative to regression risk. Require a successful game feel review, all applicable passes, the benchmark comparison, a [packaged playthrough](playtesting-and-release.md) with a fresh critique and the complete requested experience before claiming completion. If an independent reviewer is unavailable, conduct a separate player-perspective review and disclose the substitution.

If a genuine limit prevents completion, pursue alternatives and continue independent work. Preserve the playable build, sources, original target, evidence and next action. Label it a work in progress. State the verified count out of ten, unfinished passes and unverified claims. Resume from the last verified build without restarting the count. At handoff include the log, actual recorded effort, linked captures and remaining limitations with the build.

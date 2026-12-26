# Playtesting, repair and delivery

## Set up evidence while implementing

For full productions, start the [development log](quality-cycles.md) with the concept. Capture the first playable as cycle zero. Apply these tests throughout the improvement cycles. The release matrix below verifies coverage. Running its rows alone earns no improvement cycles.

Use the project's own harness where possible. Add repeatable, seedable routes that drive normal controls. Observe game outcomes, errors and timings. Prefer isolated save profiles, temporary ports and disposable sessions. Do not delete or overwrite the user's games or saves. Capture the build identifier, device, resolution, settings, input method, steps, expected result, actual result and media for failures. Keep development instrumentation out of release controls.

Test successively at rule, integration and packaged-player levels. Direct simulation tests are useful for rare states. Play the active packaged target from a clean start through completion using normal controls. Keep the build identity with each capture.

## Play with the player's information

Keep two distinct kinds of evidence. Automated routes can read state, step time and force a rare case to establish correctness. Separately play at normal speed with default camera, HUD and audio. Make decisions from visible prompts, animation, ordinary controls and audible cues only. Disable overlays, state-reading input scripts, coordinates from memory dumps, shortcuts and preselected choices. Normal-input automation can assist when driven by those same player-facing cues. Disclose it. Use telemetry afterward to diagnose a failure.

Give a fresh reviewer a goal and normal onboarding. Withhold shortcuts under test, scripted routes, the design rationale, guide and implementation. Ask them to **find, explain and use** a key feature, then identify what changed without looking up the answer. Test the opening, a pressure decision and a late payoff. A later earned save can isolate the late test. Record wrong turns, accidental success, false assumptions, missing feedback and where they needed help. Keep observed confusion open even when the underlying state changed correctly.

Separate uncoached first use from automated regression. A script reading visible text still knows the sequence and shortcuts it was given. A reviewer sampling occasional screenshots cannot judge motion, missed syllables or a short reaction window. Use real-time playback with sound and live controls for those checks. Cover [crowded interfaces](interface-direction.md#check-crowded-layouts), [story comprehension](story-and-voice.md#first-play-acceptance), [reward use](items-and-loadouts.md) and [party orders](party-rpg.md#test-from-the-information-a-player-has) where applicable. Retest the same task after repair with a new reviewer when available. Keep independent review, agent control, script, self-review and untested human experience clearly identified.

Run the [game feel acceptance tests](immersion.md#acceptance-in-play) with the same reviewer before revealing the brief. Have them repeat an action under matched conditions, then demonstrate the change in their next input. Compare the result with the intended experience afterward. Identify which observations came from live play, automated input, measurements and footage. Never report human impressions on behalf of a bot or an agent.

Capture representative uninterrupted clips of the packaged build with the unaltered game mix. Include anticipation and return to control. Do not replace or overdub audio in review evidence. Watch at normal speed and listen before stepping through critical frames. Compare the full concept, release shot and close-up motion. When a clip shows only the effect, check whether the underlying action would read with the effect hidden. Use the [production log](quality-cycles.md#real-time-release-evidence) to preserve the exact moments, player observations and corrections.

## Verify the complete journey

| Pass | Required proof when applicable |
|---|---|
| Clean launch | Start from the distributed folder or local production URL. Confirm loading, first meaningful input, onboarding, safe defaults, focus, working controls and an understandable goal. |
| Game feel and quality of life | Compare matched actions, ordinary use and pressure moments. Verify the world's response, follow-up timing, repeat comfort, interruption and restoration of control. Test each promised difference with the player-facing cues available. |
| Whole journey | Reach the midpoint and intended ending through earned actions. Observe the actual change caused by every core feature. Replay from the result screen. Verify no dead menu or unreachable promised feature. |
| Failure and recovery | Lose deliberately, retry, pause and continue. Return to title, restart the process, restore progress, change settings and verify no duplicated grants, stale state or broken navigation. |
| Agency and pacing | Compare idle, simple and skilled strategies. Test different upgrades, routes, loadouts or seeds. Measure progress and repetition against the brief. Look for unwinnable states or one strategy that trivializes active play. |
| Fast movement | Repeat the [hit and close miss](gameplay-and-progression.md#prove-fast-movement-and-contact) at the highest reachable speed in the packaged game. Verify the same consequences under frame-rate changes and that the player can see the hazard in time. |
| Presentation | Inspect opening, motion, peak action, defeat and payoff with normal HUD. Run the [interface comparison and first-use test](interface-direction.md#test-the-design-in-play) on the packaged game. Listen for timing and masking. For [repeated physical sounds](foley.md) sustain the action, turn the listener, miss contact and interrupt it. Check visual consistency, readability, animation contact, collision and camera. |
| Device and runtime | Verify target dimensions, input, frame pacing, loading and memory on representative devices. Stress crowded scenes, transitions and repeated restarts. Check logs for new exceptions and missing resources. |
| Social play | Exercise the [multiplayer checks](multiplayer.md) on real clients. |

Use the engine profiler or a measured frame timeline with actual timestamp deltas. Record median and 95th-percentile frame times, visible hitches, peak memory and load times where supported. Separate cold loading from steady play. Test the busiest route with recording off before estimating capture overhead. Report the tested renderer and hardware. Video FPS is a property of the recording.

## Capture and critique

Save clean screenshots and a short, watchable gameplay clip including setup, action, consequences and payoff. Prefer the game's recorder or a window-targeted capture with game audio. Keep private desktop content out. Use full gameplay speed to judge timing. For inspection of a local recording use Python plus FFmpeg with `drawtext` and ffprobe on PATH.

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
$review = Join-Path $PWD ('review/play-' + [guid]::NewGuid().ToString('N'))
python "$studio/scripts/review_capture.py" "./captures/play.mp4" --out $review --count 12
if ($LASTEXITCODE -ne 0) { throw 'Review failed. Check the clip, FFmpeg and output path.' }
```

Use a new or empty folder. Add `--start 5.2 --end 6.4` for a narrow motion window in seconds, with a separate output folder. `--count` ranges from 1 to 36. Each occupied interval contributes one real frame, so brief clips may have fewer samples. Open `contact-sheet.png` for timing and composition, then inspect the full-resolution timestamped frames. `metadata.json` records stream information and sample times. Inspect additional footage around fast impacts. A contact sheet cannot prove control feel or audio quality.

After the first attempt, share the brief and compare the packaged experience to it without sharing the team's assessment. If independent workers are unavailable, do a separate player-perspective pass. Ask what the player should do next, where attention goes, why they won or lost, which moments drag, what looks unfinished and whether another attempt changes their strategy. Name concrete examples with timestamps. Distinguish observations from predictions about fun.

## Fix and recheck

- Treat crashes, data loss, unreachable completion, broken core interactions, missing content, shipped placeholders and failed game feel criteria as blockers. Next address confusing goals, unearned victories, unfair failure, choppy movement, visual drift, audio masking and accessibility defects. Fix high-impact root causes first.
- Reproduce the defect, change the responsible system, rerun the same route and compare new evidence. Rebuild, repeat the main journey and check adjacent transitions, including the strengths the reviewer praised. For a feedback-driven revision, make a clean return playthrough an internal milestone before adding content. If repeated attempts fail, change technique or simplify optional scope. Never hide failures by weakening tests.
- When a test cannot run, pursue another valid route and finish independent work. Record the precise remaining risk. Preserve the last runnable build, changes and next action if a real blocker prevents completion. Do not describe an unplayed or partial build as complete.

## Deliver

Before calling a full production complete, apply the [completion criteria](quality-cycles.md#completion-and-interruptions). Include the reviewed cycle count and evidence folder with the handoff, separate from runtime files. Open the final report from the delivery location. Verify its images, comparisons and links, including the original benchmark and a matched capture from the packaged game. Report missing evidence or remaining issues explicitly.

Package a runnable artifact and verify it from a fresh location without development-only paths. Include required dependencies, compatible runtime assets, credits and licenses. Keep editable project and source art available separately with reproduction steps. Exclude credentials, private profiles and restricted raw assets.

Lead with a launch link or command, controls and goal. Link to the playable package or local server, sources, screenshots, gameplay recording and credits. Summarize the tested paths, measured performance, material choices and limitations. State explicitly when tests used automation, simulation or emulation. Keep the local experience available as requested. Never push, publish or deploy as an incidental part of testing.

For background on repeatable player routes see [Ubisoft's client bots](https://www.gdcvault.com/play/1026382/Automated-Testing-Using-AI-Controlled) and [EA's cross-title testing](https://gdcvault.com/play/1028924/AI-Summit-AI-for-Testing).

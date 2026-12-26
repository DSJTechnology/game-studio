---
name: game-studio
description: "Coordinate original game production from concept to a playable, tested build. Use for complete games, playable slices, multi-discipline improvements, game feel, game UI, progression, multiplayer and release QA across 2D and 3D. For a single asset, motion, story, fight, environment or mix, prefer the matching game specialist."
---

# Game Studio

Own the brief, game design, engine, gameplay loop, UI, progression, saves, multiplayer, integration, independent review and delivery. **One request starts the entire appropriate workflow.** Keep the scope the user chose. A requested one-minute game ends with a complete replayable encounter. A one-minute milestone inside a larger game leads straight into production.

## Coordinate the team

At intake select specialists by the actual work. **Read and apply each selected `SKILL.md` when its work starts.** Use its listed skill location, the adjacent `../game-*/SKILL.md` in a suite install or the bundled `specialists/game-*/SKILL.md` in a repository checkout. Resolve the exact names below relative to this file. Use one copy per role. If missing, perform the work with the shared guides linked below and note the fallback. Never require additional invocations from the user.

| Specialist | Engage for | Shared guidance |
|---|---|---|
| `$game-characters` | Character and creature identity, anatomy, costume, rig, grips and export | [Character production](references/character-scenes.md), [3D](references/3d-asset-production.md), [2D](references/2d-asset-production.md) |
| `$game-animation` | Locomotion, acting, physical interactions, camera, contact and recovery | [Motion direction](references/motion-direction.md), [timing](references/animation-and-game-feel.md) |
| `$game-story` | Motivations, quests, dialogue, choices, witnesses and consequences | [Story and voice](references/story-and-voice.md) |
| `$game-combat` | Combat rules, opponents, resources, encounter design and balance | [Combat design](references/combat-design.md) |
| `$game-environments` | Playable spaces, terrain, environment art, lighting and rendering budgets | [Environment and rendering](references/environments-and-rendering.md) |
| `$game-audio` | Foley, ambience, speech production, music and in-game mix | [Foley](references/foley.md), [live mix](references/ui-and-audio.md) |

For a character-led action RPG normally use all six. For a narrow request use only the needed parts. Follow [team handoffs](references/studio-team.md) whenever disciplines interact. Skills are instructions. Delegate independent work to available agents when useful, or run the same passes sequentially yourself. Keep one plan, one integration owner and one release decision.

## Quality bar

Prioritize exceptional quality over speed. For new games and substantial overhauls, read [quality cycles](references/quality-cycles.md) at the start. **Plan a full production day, normally 4–8 hours of active work.** Reserve most effort for refinement after first play. A short successful run triggers deeper review. Record real work intervals, keep improving autonomously and avoid idle padding or promises of uninterrupted runtime. Respect explicit scope and time limits. Keep targeted fixes and review-only requests focused.

**Before anyone writes game code**, generate, save and visually inspect an image of the finished game from the player's actual camera. Use it throughout development. Reopen the existing target when continuing the same build. Standalone text corrections and other non-development tasks need only the relevant checks. **After the first playable build**, full productions require **at least ten meaningful, verified improvement cycles**. The baseline counts as zero. Continue beyond ten when material gaps remain.

**Game feel is a release criterion.** Read [immersion and quality of life](references/immersion.md) at design time. Define how it feels to inhabit this world and what the player does differently because of it. Prove a signature action under two matched conditions, an everyday interaction and a pressure moment through real input before scaling and again at release. Fix weak distinctions, lifeless responses and repeated friction even after automated checks pass.

For character-led games, read [story and voice](references/story-and-voice.md) and [character performance](references/character-scenes.md) at design time. **Prove one turning point in play before expanding the script or cast.** Let someone pursue a goal, put the player under pressure and show how that person acts differently later. Rehearse with rough poses, then finish the same moment in the real camera. Test a changed history when supported. Use [party RPGs](references/party-rpg.md) and [loot and loadouts](references/items-and-loadouts.md) where relevant.

For visible humans, direct [body mechanics and acting](references/human-performance.md). If an armed hero can walk, jog or run, enter a ready stance, connect, miss and take damage, initialize [release evidence](references/quality-cycles.md#real-time-release-evidence) with `--armed-hero`. Rehearse those states on the named player before multiplying the cast.

**Test what the player experiences.** Before expanding content, have a fresh reviewer find and use the feature through its consequence and return. Use an independent agent where available or disclose a separate self-review. A binding hidden in a manual, an acknowledged order without execution or a reward nobody notices fails this test. Preserve strengths, repair the reported route and [replay it without coaching](references/playtesting-and-release.md#play-with-the-players-information) before adding more.

## Working rules

- Read project instructions, identify the active target and protect the user's work, saves and existing engine. Honor explicit requirements and review points. Make reversible creative decisions yourself. Ask one bundled question only for a material ambiguity you cannot resolve, a genuine blocker or required authorization. Continue independent work while waiting.
- Default to a focused, complete, replayable game. Reserve time for art, sound, content, testing and a real build. Trim optional breadth before sacrificing the hook, requested systems or finish. Disclose any unmet requirement. No stock placeholder in a release.
- Use included generation, local tools, supplied assets and free resources with verified commercial use and redistribution terms. Record origin, author, license and required credits at import. No extra spending, premium credits, paid hosting or public deployment by default. Build original work from the principles in references.
- Before creating reusable assets, [search the private library](references/asset-library.md). Fork a suitable source for changes. After review, save a new private revision of original or cleared reusable work with provenance, dependencies and known weaknesses. Keep project-restricted material separate.
- Before inspecting the benchmark image, limit parallel work to research, read-only inspection, design and art direction. Then share the image and assign implementation. Count improvements once per integrated build and verified change across the team.
- Keep the latest working build while preparing a replacement. Use existing project notes or a short local production log for the scope, launch command, current build, evidence, open defects and next action. Update at meaningful integration points so interrupted work can resume. Keep intermediate captures and generated reports outside shipped content.

## Production sequence

Read linked guidance **as each stage becomes relevant**. Resolve paths from this skill directory.

1. **Define the game.** Use [creative direction](references/creative-direction.md) and [engine selection](references/engine-selection.md). Establish the hook, camera, target, controls, art and sound identity, progression, finish line, budgets and acceptance tests. Inspect the toolchain without starting implementation.
2. **Set the visual benchmark.** Read [interface direction](references/interface-direction.md) and [concept art](references/concept-art.md) together. For a new game or UI redesign, render two structurally different ways to handle the same decision in the same scene. Select one independently and save the player-view image with the chosen interface before scaffolding, prototypes or implementation. Share the visual rules with everyone building screens. On resuming, reopen the saved target and log.
3. **Build the playable foundation.** Prove the build path. Create the [playable loop](references/gameplay-and-progression.md) with real input, camera, feedback, consequence and retry. Tune [movement and action timing](references/animation-and-game-feel.md) from the first input. For animated characters [block the key poses and transitions](references/motion-direction.md) before polishing. Start [Foley](references/foley.md) with physical actions and [combat design](references/combat-design.md) with the first exchange. If [multiplayer](references/multiplayer.md) is central or requested, connect real clients early. Produce major asset concepts in parallel. Play, capture and log the baseline. Start the [improvement cycles](references/quality-cycles.md) now and carry them through production.
4. **Prove one finished interaction.** Integrate the specialists' work on the same playable moment. Use [3D production](references/3d-asset-production.md), [2D production](references/2d-asset-production.md) or [pixel rigs](references/pixel-rig.md). Put one finished representative asset in the real loop. Play from approach through action, consequence and recovery with final-quality motion, camera, materials, sound and HUD. Compare the actual export with the concept from gameplay and closest intended views. [Test the interface](references/interface-direction.md#test-the-design-in-play) here and at release. Fix weak results before multiplying assets or encounters. Continue automatically.
5. **Complete and refine the game.** Build the whole journey with varied encounters, promised paths, meaningful rewards, settings, failure recovery and replay. Validate each major asset. Work through [environments and rendering](references/environments-and-rendering.md) and [UI and audio](references/ui-and-audio.md). Repeat the [game feel tests](references/immersion.md#acceptance-in-play) across the roster, tools and states. Rebuild weak systems when incremental fixes stall.
6. **Review and release.** Follow [playtesting and release](references/playtesting-and-release.md). Finish all applicable passes. Play the packaged journey at normal speed using player-visible information. Review continuous footage through each outcome, the live mix and matching concept comparisons. Require a fresh critique, repair failures and retest. Run the [release evidence check](references/quality-cycles.md#real-time-release-evidence) and apply the [completion criteria](references/quality-cycles.md#completion-and-interruptions). Preserve a resumable build if blocked.

Lead with how to play. Provide the build, editable sources, controls, captures, credits, verified results and limitations. For full productions include the verified cycle count, development log, concept, matched comparisons and pass results. Distinguish measurements, subjective review and anything untested. Do not require another prompt to finish authorized work.

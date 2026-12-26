# Game Studio

Seven Codex skills for building and playtesting original 2D and 3D games. Start with `$game-studio` for a whole game. It selects the relevant specialists, integrates their work and owns the final playable build. Call a specialist directly for a focused change.

[Releases](https://github.com/DSJTechnology/game-studio/releases) · [Changelog](CHANGELOG.md) · [Production workflow](SKILL.md) · [Game feel](references/immersion.md) · [Release checks](references/quality-cycles.md)

## Reuse assets and test human motion

The [private asset library](references/asset-library.md) keeps editable revisions and dependencies outside the skill. Search with `python -B scripts/asset_library.py search`. For optional [NVIDIA SimReady](https://huggingface.co/datasets/nvidia/simready-assets) discovery run `python -B scripts/simready.py index` once, then `python -B scripts/simready.py search wooden crate`. Search stays offline. The optional `fetch` command retrieves one named package with a size limit. Check its terms and credits before importing.

For [human performance](references/human-performance.md), compare a moving character in matched views. Games with all six armed player actions use `python -B scripts/review_cycles.py review/log.json --init --armed-hero` to initialize [separate evidence](references/quality-cycles.md#real-time-release-evidence) for walking, jogging, guard, hit, miss and incoming damage.

## Which version am I using?

The [VERSION](VERSION) file identifies the suite release. Run `python -B install.py --version` in a checkout or open `game-studio/VERSION` in your installed skills directory. Each installed specialist carries the same marker. New playtest reports record the starting release under **Review notes**.

For a repeatable test, download the source ZIP from a [specific release](https://github.com/DSJTechnology/game-studio/releases) and follow the installation steps below. A checkout of `main` may contain changes since the last tag. Use `git describe --tags --always --dirty` to identify its exact revision.

## Install

From a workspace outside your Codex skills folder, run these commands with Python 3.11 or newer. Use `python3` if that is your Python command.

```sh
git clone https://github.com/DSJTechnology/game-studio.git
cd game-studio
python -B install.py
```

The installer creates seven sibling folders in `$CODEX_HOME/skills`, defaulting to `~/.codex/skills`. Restart Codex and open a new chat. For a ZIP download, extract the repository and run `python -B install.py` inside it. Use `--skills-dir PATH` to choose a different skills directory. The installer copies local files only. Engines and asset libraries are separate.

To update, run the following from your checkout. If you previously cloned this repository directly into `~/.codex/skills/game-studio`, run the same commands there. The installer leaves that checkout in place and adds its specialists alongside it.

```sh
git pull --ff-only
python -B install.py --update --dry-run
python -B install.py --update
```

Inspect the preview for local edits. Updates back up replaced files in a ZIP inside the destination skills directory. Extra files stay in place. A plain install refuses to overwrite differing files.

## Choose a skill

| Skill | Example request |
| --- | --- |
| [`$game-studio`](SKILL.md) | Create a complete action RPG with a consequential choice and two ways to win. |
| [`$game-characters`](specialists/game-characters/SKILL.md) | Repair my character's shoulder deformation, hand grip and exported materials. |
| [`$game-animation`](specialists/game-animation/SKILL.md) | Give this armored runner convincing weight through turns, stops and landings. |
| [`$game-story`](specialists/game-story/SKILL.md) | Make the ferryman remember a promise after a party change and a reload. |
| [`$game-combat`](specialists/game-combat/SKILL.md) | Give my boss a readable counter and test two viable builds. |
| [`$game-environments`](specialists/game-environments/SKILL.md) | Light this flooded quarry so the escape route stays visible in a fight. |
| [`$game-audio`](specialists/game-audio/SKILL.md) | Make a blocked hit distinct from a miss and keep warnings audible. |

The coordinator shares one gameplay reference, action timing and test route. It can delegate independent work when agents are available or perform the same passes itself. The [handoff example](references/studio-team.md) follows a rescue from first input to the next visit. Each specialist can also work on its own. The shared guides and tools stay in `game-studio`.

## Try it

Open a **separate game project folder** in Codex and start a new chat. Include `$game-studio` in your request.

### Reusable prompts

| Prompt | What you get |
| --- | --- |
| [Test Game Studio](prompts/test-game-studio.md) | Paste it unchanged to let the skill pick a genre. Includes a scorecard for comparing playtests. |
| [60-second action RPG](prompts/60-second-action-rpg.md) | Supply one idea or let the skill invent one. Try two upgrades in a complete, replayable encounter. |

Both prompts target about one minute of active play per successful run. Allow time for production and refinement.

### Other examples

> Use $game-studio to build a small browser game where I pilot a rescue skiff through a flooded railway station. The empty boat should turn quickly. Each passenger adds momentum and makes docking harder. Give me three rescue routes, a quiet moment back at the jetty, and a reason to try again. Deliver a playable local build, editable source and playtest evidence.

For an existing project, describe the moment that needs work and what you want to preserve.

> Use $game-studio to improve the first boss fight. Keep the spell timing. Make it clear who the boss is targeting and what will hit them. Replay the fight with a crowded HUD and show me the result.

## How it works

1. **Set the target.** Define the player experience, inspect available tools and compare two interface designs in the same player view before coding.
2. **Prove one interaction.** Build a playable loop and bring one representative asset to finished quality. Check weight, timing, camera, sound and consequences together.
3. **Build the full journey.** Cover onboarding, changing decisions, recovery, progression and replay. Preserve an existing project's engine and conventions.
4. **Play, improve and retest.** Full productions call for at least ten verified improvements after the first playable build. Each needs a meaningful change, a comparison and a regression check.
5. **Deliver the game.** Keep a launchable build, editable sources, controls, credits, captures, verification results and an honest account of remaining limitations.

The default full-production plan budgets 4–8 hours of active work. Session length, available tools and results vary. Explicit time limits and focused requests take precedence. Extra spending, paid hosting and public deployment require separate authorization.

## Guides and tools

| Area | Start here |
| --- | --- |
| Direction | [Engine selection](references/engine-selection.md), [concept art](references/concept-art.md), [interface design](references/interface-direction.md) |
| Art and motion | [3D assets](references/3d-asset-production.md), [2D assets](references/2d-asset-production.md), [pixel rigs](references/pixel-rig.md), [animation](references/animation-and-game-feel.md), [motion direction](references/motion-direction.md) |
| Player experience | [Combat](references/combat-design.md), [story and voice](references/story-and-voice.md), [party RPGs](references/party-rpg.md), [loot and loadouts](references/items-and-loadouts.md) |
| Sound and world | [Foley](references/foley.md), [UI and audio](references/ui-and-audio.md), [environments](references/environments-and-rendering.md) |
| Acting and continuity | [Direct a scene](references/character-scenes.md), [compare story routes](scripts/check_story_routes.py), [measure planted contacts](scripts/check_contacts.py) |
| Testing | [Playtesting and release](references/playtesting-and-release.md), [multiplayer](references/multiplayer.md), [review log and report](references/quality-cycles.md) |

Use Python 3.11 or newer for the standalone helpers. Clip checks and capture review use FFmpeg and FFprobe. Contact sheets need FFmpeg's `drawtext` filter. The 3D inspection tools run inside Blender. Engines, exporters and generation services depend on the project and your setup.

To test the installer and skill layout in temporary directories, run `python -B -m unittest discover -s tests`. For a quick tool test, run these commands from the repository root. Choose fresh output folders.

```sh
python -B scripts/inspect_environment.py --project .
python -B assets/kestrel.py ./kestrel-preview
python -B scripts/review_cycles.py ./sample-review/log.json --init
```

The commands print a tool inventory, bake an example sprite animation and initialize a blank review log. Open `kestrel-preview/preview.html` to inspect the animation. The inventory can include local paths and hardware details. Review it before sharing.

Keep project logs and captures outside the distributed game. The checker validates evidence files, recorded intervals and required observations. Judging responsiveness, dialogue and clarity still takes actual play.

# Game Studio

A Codex skill for building and playtesting original 2D and 3D games from a single brief. It guides Codex through concept art, a playable first build, asset production, game feel, testing and delivery.

[Production workflow](SKILL.md) · [Game feel](references/immersion.md) · [Release checks](references/quality-cycles.md) · [Download ZIP](https://github.com/DSJTechnology/game-studio/archive/refs/heads/main.zip)

## Install

Clone the skill into your Codex skills directory. This command works in PowerShell, Bash and Zsh with the default Codex home.

```sh
git clone https://github.com/DSJTechnology/game-studio.git "$HOME/.codex/skills/game-studio"
```

If you use a custom `CODEX_HOME`, put the folder under its `skills` directory instead. For a manual install, extract the ZIP and rename `game-studio-main` to `game-studio`. Check that `SKILL.md` sits directly inside that folder. Restart Codex to pick up the skill.

To update a Git installation, run `git pull --ff-only` from the installed skill directory.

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

For a quick local test, run these commands from the repository root. Choose fresh output folders. Use `python3` if that is your Python command.

```sh
python -B scripts/inspect_environment.py --project .
python -B assets/kestrel.py ./kestrel-preview
python -B scripts/review_cycles.py ./sample-review/log.json --init
```

The commands print a tool inventory, bake an example sprite animation and initialize a blank review log. Open `kestrel-preview/preview.html` to inspect the animation. The inventory can include local paths and hardware details. Review it before sharing.

Keep project logs and captures outside the distributed game. The checker validates evidence files, recorded intervals and required observations. Judging responsiveness, dialogue and clarity still takes actual play.

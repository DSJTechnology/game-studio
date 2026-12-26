# Game Studio changelog

All seven skills share one release number. Each entry links to the corresponding GitHub release. Use the same game brief and hardware for [side-by-side playtests](prompts/test-game-studio.md#compare-skill-versions).

## v2.0.0-beta.2 — 2026-12-26

[GitHub prerelease](https://github.com/DSJTechnology/game-studio/releases/tag/v2.0.0-beta.2) · [Compare with beta.1](https://github.com/DSJTechnology/game-studio/compare/v2.0.0-beta.1...v2.0.0-beta.2)

- The private asset library tracks source revisions, dependencies, credits, status and verification. Start an edit from a verified fork. Reference-only records keep restricted files in place.
- Optional NVIDIA SimReady search caches a revision-pinned directory index locally. A size-limited fetch retrieves one selected package with dependencies and notices. The public suite contains no game assets from that catalog or private projects.
- Character and animation guidance connects anatomy, intent and equipment fit to observed movement. An optional armed-hero profile requires separate evidence of the same player walking, jogging, entering guard, hitting, missing and taking damage through recovery. Existing v4 logs remain readable.

**Beta status.** Tests cover the tooling and evidence format. A complete game made with these changes still needs an independent playtest.

## v2.0.0-beta.1 — 2026-12-26

[GitHub prerelease](https://github.com/DSJTechnology/game-studio/releases/tag/v2.0.0-beta.1) · [Compare with the last single-skill build](https://github.com/DSJTechnology/game-studio/compare/60b9be4...v2.0.0-beta.1)

First official release of the seven-skill suite. Existing `$game-studio` prompts still work.

- The coordinator selects specialists for characters, animation, story, combat, environments and audio. Each specialist also works directly on a focused request.
- A shared handoff guide connects input, animation, world state, sound and release checks around one playable interaction.
- The installer sets up all seven skills, previews updates and backs up replaced files. Every installed folder contains the same `VERSION` marker.
- New review logs and HTML reports identify the Game Studio release used at the start of production. Older logs remain readable without an inferred version.

**Beta status.** Installation and routing have been tested. A full game produced end to end with all six specialists still needs evaluation.

## Before version tags

These commits document the earlier work without assigning retroactive release numbers.

| Revision | Milestone |
| --- | --- |
| [ded17a7](https://github.com/DSJTechnology/game-studio/commit/ded17a7) | Introduced the coordinator and six specialists. |
| [60b9be4](https://github.com/DSJTechnology/game-studio/commit/60b9be4) | Added the one-minute test and action RPG prompts. |
| [4df73c2](https://github.com/DSJTechnology/game-studio/commit/4df73c2) | Added character direction, story route checks and contact measurements. |
| [05ec662](https://github.com/DSJTechnology/game-studio/commit/05ec662) | Published the original single-skill workflow and tools. |

## Release convention

Use `vMAJOR.MINOR.PATCH` for stable releases. Increment the major number for incompatible changes, minor for compatible features and patch for compatible fixes. Number previews of the same release in order, for example `v2.0.0-beta.1`, `v2.0.0-beta.2` and `v2.0.0-rc.1`.

For each release, update `VERSION` and add a dated changelog entry with a comparison link. Run the suite tests and verify a fresh installation. Create an annotated Git tag matching `VERSION` at the tested commit, then publish the matching GitHub release. Mark previews as prereleases. Publish corrections under a new tag and leave existing tags in place.

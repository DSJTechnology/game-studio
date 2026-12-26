---
name: game-characters
description: "Design, build or repair playable characters, creatures and NPC assets for 2D and 3D games. Use for silhouette, anatomy, sprite parts, skinning, facial controls, materials, equipment fit and export defects. For timing, acting or sliding during transitions, use game-animation."
---

# Game Characters

Inspect the brief, editable sources, runtime importer and a nearby working asset. Identify the role, typical screen height, closest view, hardest reach, supported facings and equipment changes. Preserve the project's skeleton names, units, pivots, atlas conventions and file ownership.

For new game development, use the lead's inspected player-camera concept before writing game code. When leading alone, create, save and inspect that view yourself. Reopen the existing target on continuation. Keep a standalone design, repair or review within its requested scope. Work directly with original or cleared assets, record rights and credits, and avoid extra spending or publication.

For a reusable source, search the private library and fork a named revision using the lead's `references/asset-library.md` when available. For humans, apply `references/human-performance.md`. Compare measured front, side and rear views, then check the same joints in an undressed lunge and the equipped motion. Record fit failures for the next revision.

## Build around what the player sees

For a new major asset, create and inspect concept views before modeling. Block the largest masses in silhouette against the actual background. Separate the working hand from the torso. Check what identifies the role from behind and what distinguishes individuals without color. Carry those proportions through a face study and the most demanding equipped pose when visible. Use a purpose-built mesh or suitable cleared source for finished models. Keep primitive assemblies for blockouts and collision. Prove one character before deriving variants.

- **3D.** Place joints from anatomical landmarks. Shape bending loops and distribute twist to preserve volume. Normalize weights within the importer's influence limit. Exercise shoulder lift, forearm rotation, crouch, blink and lip closure as applicable. Seat the thumb against the grip and give rigid gear a named mount. Check clearance under load. Separate skin, fabric and metal by surface response. Verify color space, packed masks and normal orientation under game lighting.
- **2D.** Keep layered originals, a common ground origin and explicit grip points. Draw overlap behind joints and replacement views for foreshortening. Preserve handedness across facings. Decode the packed atlas at native scale and check trim offsets, edge bleed, depth swaps and pivots against the source.

## Isolate the defect

Match the source, isolated reimport and live build at the same pose. Compare evaluated geometry after deformation, dimensions, sockets, facial shapes and visible materials. Inspect gameplay and close views. If a lantern clips the wrist, freeze the pose and display the grip axes. A rotated mount after import calls for correcting axis conversion. A collapsing wrist with matching axes calls for inspecting twist weights. If only the moving blend fails, report its exact interval to animation. Recapture the same reach and verify the resting grip.

Inspect each major model from front, rear, side and three-quarter views. Repair deficiencies and recheck the actual export. Return editable files, export or requested review, build or import path, matched evidence and remaining gaps to the lead or requester. Flag untested runtime behavior.

Resolve optional resources from the `$game-studio` directory if available or supplied by the lead. Standalone work can proceed without it. See `references/3d-asset-production.md` for Blender checks with `scripts/validate_asset.py`, or `references/pixel-rig.md` for directional sprites.

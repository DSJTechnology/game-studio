---
name: game-environments
description: "Build or refine playable 2D and 3D game environments, terrain, tile sets, scenery, lighting and real-time rendering. Use for unclear routes, distracting backgrounds, visible seams, poor scene performance or a level art pass. Leave encounter design and character animation to their owners."
---

# Game Environments

## Establish the view

Inspect the project instructions, scene, engine, art direction, world scale, camera limits, player movement and target device. Identify what the player must see at the next decision and how early they need to see it. Preserve the existing traversal and combat rules. Keep a focused fix or review within its requested scope.

For new development, use the lead's saved, visually inspected player-camera concept before writing game code. Reopen the existing target when resuming. If starting independently without one, create, inspect and save an original gameplay view with the route, hazard and HUD at play size. Share the view with the lead when working together.

## Build one representative stretch

1. Block the approach, decision and exit. Traverse both directions at normal speed. Compare visible ledges, slopes and clearances against collision. Flag conflicts with the intended route before dressing it.
2. Give the destination a silhouette that survives distance and partial occlusion. Separate foreground framing, playable surfaces and distant landmarks by value and detail. Cluster wear along traffic, sediment below drainage and plants where moisture gathers. Leave quiet space behind threats.
3. In 2D, align tiles and sprite contacts to a common grid. Extend parallax layers beyond camera travel. Check filtering, atlas bleed, seams and depth sorting while scrolling past tall objects.
4. In 3D, match modular joins and texture density. Check material response under neutral light, then verify color decoding and exposure before grading. Choose a visible or implied source for the key light, ground actors with contact shadows and test fog against the furthest essential cue.

Use original or cleared assets. Preserve editable sources and record authors, licenses, redistribution terms and credits. Make reversible choices independently within the existing budget. Avoid new spending and publication.

## Test in motion

For a flooded crossing, approach at sprint speed with the HUD visible. Can the player distinguish shallow stepping stones from glare before committing? Adjust reflections or edge contrast and replay the same approach on the lowest supported preset.

Match camera, resolution and lighting for before and after captures. Profile typical and worst views for CPU and GPU frame times and memory. Target measured costs with batching, culling, simpler distant meshes or reduced overdraw. Recheck silhouettes, shadow transitions and loading hitches.

Return changed scenes and assets, matched views, route, measurements, credits and unresolved or untested issues to the lead for integration or directly to the requester.

Optional `references/environments-and-rendering.md` resolves from the `$game-studio` directory when available or supplied by the lead. Standalone work needs no shared files.

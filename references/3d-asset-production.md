# 3D asset production

Use for every major visible 3D asset. A major asset is a focal character, primary opponent, vehicle, interactive mechanism, prominent landmark or recurring object central to identity or play. Group minor variants under reviewed families and inspect them in context.

Search the [private asset library](asset-library.md) for a suitable starting point. Choose a tool per task and compare reimported geometry and motion under matched conditions. Keep the source revision and record new findings for the next user of that asset.

## Establish the contract

For organic characters, follow the [performance proof](character-scenes.md#prove-one-character-under-the-hardest-camera) before building a shared roster. Reject toy-like anatomy, segmented bodies, stiff hands and painted-on expressions when they miss the target, including on fully custom meshes. Confirm exported UVs, maps, skin weights, expressions and clips survive the exact runtime import path. If it only supports rigid pieces or vertex colors, repair or replace that path before relying on it for a high-fidelity hero.

- Start from the pictured concept, gameplay camera and intended use. Record real dimensions, world units, up and forward axes, pivot or grip, contact points, animation range, material names, sockets, collision and maximum simultaneous instances. Define budgets using actual screen coverage and target-device profiling.
- Preserve editable source and supplier originals. Use versioned exports. Avoid regenerating over hand-edited scenes. Build in a fresh background Blender process or an isolated working scene. Never clear an unrelated live scene.
- For free library assets verify the exact item's provenance, modification, attribution and redistribution conditions before use. Capture the source URL, author, license and changes. Rework scale, materials, shape language and rig to fit. Exclude restricted raw source from redistributable packages and provide retrieval instructions where required.

## Construct, surface and animate

1. **Shape.** Work from primary silhouette to secondary construction to surface detail. For Blender Python, build cross-sections along a designed profile, bridge corresponding edge loops with controlled winding, shape tapers and intentional asymmetry, then add supporting edges or subdivision where curvature needs it. Use explicit mesh topology, sculpting and retopology, or suitably authored assets. A cluster of stock primitives cannot be the finished model.
2. **Construction.** Make thickness, seams, panel breaks, joinery, fasteners, wear and moving clearances follow function. Check plausible proportions and anatomy. Vary edge radii at real scale. Use bevels, smooth surfaces, intentional hard edges and appropriate split or weighted normals. Examine silhouette against light and dark backgrounds.
3. **Mesh.** Remove hidden waste, duplicate surfaces and accidental intersections. Check winding, shading, UV seams, tangents, non-manifold areas that should close and topology at bending joints. Unwrap at consistent density with sufficient padded islands. Bake high-frequency relief when geometry is expensive. Test mip levels.
4. **Materials.** Set base color without baked scene lighting for PBR. Use appropriate roughness and metallic response, normal and ambient occlusion detail, and emissive or transparent effects where justified. Use sRGB for color and linear data for masks and normals. Confirm channel packing and normal orientation in the target importer. Bake unsupported procedural nodes. Avoid double darkening from baked and runtime occlusion. For painted or stylized art, preserve deliberate value shapes.
5. **Rig and contact.** Define a stable rest pose, skeleton, named mounts and grip orientation. Check joint placement, bend loops, normalized weights and attachment inheritance. Exercise reach, maximum flexion, locomotion and interruption. Validate actual deformation and contact. Use rigid pivots for mechanical parts. Keep collision geometry purpose-built and separate from visible surfaces.
6. **Runtime.** Create progressively cheaper LODs when distance and density warrant it. Preserve outlines, pivots, material identity and animation across switches. Export using the engine's proven interchange path, commonly GLB for browsers or FBX for established character pipelines. Verify units, axes, root motion and clip ranges on reimport.

## Review against the concept

For uncertain designs or imported meshes, render a quick draft before detailing. Match the concept's view and pose. Compare silhouette, proportions, joint placement, surface response and lighting side by side at gameplay size. Name the most visible discrepancy and the change expected to resolve it. Save a version, change that cause and recapture with the same framing, exposure and pose. Keep improvements that survive comparison and undo regressions. If the source shape is wrong, correct it before tuning light or effects. Use close-ups for faces and contact surfaces. See [the reference review workflow](https://x.com/de1lymoon/status/2135367377093050517).

## Inspect the actual export

The bundled scripts run in a **separate** Blender 4.5 background process using Blender's own Python and NumPy. Use trusted local `.blend`, `.glb`, `.gltf` or `.fbx` files with their dependencies. Isolate one asset and one LOD per run. Keep the flags in this order, including `--python-exit-code 1` before `--python`. Example from a project root, with illustrative budgets to replace with project values.

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
$inventory = python "$studio/scripts/inspect_environment.py" --project "$PWD" | ConvertFrom-Json
$blender = $inventory.tools.blender[0]
$asset = (Resolve-Path -LiteralPath './art/hero.glb').Path
$review = Join-Path $PWD ('review/hero-' + [guid]::NewGuid().ToString('N'))
$flags = @('--background','--factory-startup','--disable-autoexec','--python-exit-code','1','--python')
& $blender @flags "$studio/scripts/validate_asset.py" -- $asset --out "$review/audit.json" --require-uv --max-tris 40000 --max-materials 5 --max-texture-size 2048
if ($LASTEXITCODE -ne 0) { throw "Inspect Blender output and $review/audit.json" }
& $blender @flags "$studio/scripts/render_asset_views.py" -- $asset --out "$review/views" --front=-Y --size 640 --samples 16
if ($LASTEXITCODE -ne 0) { throw 'Asset views failed' }
```

- Select the compatible Blender executable when multiple versions are detected. On other platforms pass those same arguments to the selected executable. Use a fresh JSON path and a new or empty views folder. Neither script saves the source scene.
- Validation reports errors, warnings, per-surface details, textures and totals. `--max-tris` includes visible instances. `--max-materials` counts unique used materials. `--max-texture-size` limits the largest dimension. All budgets are optional. `--require-uv` requires usable active UVs. Add `--require-rig` for skinned assets. This checks for a bound armature with positive deform weights. Review incomplete coverage, UV quality, material assignments and nonstandard shaders separately. Resolve warnings in context.
- With `--require-uv` a fully collapsed active UV layer fails even if it spans two axes. Partial collapse warns. Inspect `uv_collapsed_tris` against `uv_checked_tris` per mesh. For textured surfaces, preview a checker to locate stretch, seam discontinuities and uneven scale. Distinguish intentional mirrors or palette sampling from lost detail.
- The snapshot uses evaluated viewport geometry at the saved frame on the active view layer, filtering render-disabled objects. `--front` selects the world axis toward the camera, one of `-Y`, `+Y`, `-X` or `+X`. Inspect `front.png`, `rear.png`, `side.png` and `three-quarter.png`. Correct visible deficiencies, render again and compare the same views. A clean report alone never clears an asset.

**Check real size before accepting the renders.** The preview recenters and rescales the model. Audit the prepared source and isolated reimport at a matching pose. Compare `bounds_m` and each mesh instance's `origin_m` in Blender world XYZ. Unitless scenes assume one meter per unit. Loose vertices can expand the bounds. Verify floor or grip alignment at the intended root separately. For a known upright height, add e.g. `--expect-height-m 1.8 --height-tolerance-m 0.005` to validation. This tests aggregate Z extent in meters. Omit the tolerance for ±1%.

Compare mesh and bone counts, mapped texture channels, clip names and durations against the export plan. Explain intentional changes such as merged parts. Play a named clip from the reimport and check its start, extreme pose, end and attachment motion. A weighted rig can survive while its clips are missing.

## In-engine proof

Put the first finished asset into the real playable loop. Check silhouette at the closest and typical distance, moving and resting, in the darkest and brightest expected light, with player UI and a meaningful interaction. Inspect exported maps, skinning, pivot, contacts, scale, camera clearance, LOD transitions and frame time. If an importer drops material maps or skeletal data, fix the pipeline or use a supported representation that preserves the intended look and behavior **before** producing the rest. Keep a gameplay capture of this proof, then proceed automatically. Reapply the checks to every major asset.

See [Ubisoft's art and movement integration](https://www.ubisoft.com/en-us/company/careers/locations/articles/ubisoft-philippines-is-an-up-and-coming-powerhouse-of-aaa-game-development-with-assassin-s-creed-shadows).

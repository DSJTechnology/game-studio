# Reuse and improve production assets

Search before building a new family of props, characters or motions. Compare the best candidate with the project's concept and camera. Reject mismatched scale, style, topology, animation coverage or rights. A strong existing asset can inform construction even when the game needs a new silhouette.

## Private sources

Run these commands from the Game Studio skill directory. Both tools default to `$CODEX_HOME/game-studio-library`, falling back to `~/.codex/game-studio-library`. To isolate a project put `--root PATH` before the subcommand. Keep private files, manifests and reports outside shared repositories and release packages.

```sh
python -B scripts/asset_library.py search
python -B scripts/asset_library.py search lantern --tag coast
python -B scripts/asset_library.py show harbor-lantern@1
python -B scripts/asset_library.py fork harbor-lantern@1 /work/lantern-v2
```

Use actual IDs and paths. Fork a specific revision to a new directory. Work on that copy. Keep the project self-contained. Record the ID and changes in the project's credits or source inventory. Inspect the rig, units, material slots, textures and runtime dependencies before assuming compatibility.

After building or improving reusable work, archive only source files cleared for the intended reuse. An example for a packed original with a sidecar follows. Substitute the actual creator, terms and evidence.

```sh
python -B scripts/asset_library.py add harbor-lantern /work/lantern-v2/lamp.blend --include /work/lantern-v2/glass.png --parent harbor-lantern@1 --tag coast --tag prop --credit "Studio artist" --license "Original, private studio use" --provenance "Project credits, entry 14" --status candidate --notes "Adjusted handle for gloves. Recheck grip on small rig." --allow-copy
python -B scripts/asset_library.py verify
```

- First import omits `--parent`. A later version defaults to the latest same-name revision. Supply the actual parent for a branch. Keep third-party notices and earlier modification history with each derivative.
- `--allow-copy` records an existing right to make local copies. It does not grant rights. When reuse is unclear or project-restricted, use `--status reference` without that flag for a private pointer and hash only, or skip the item. Separate original geometry from bundled engine samples, voices and licensed animation. No mixing private client projects. After clearing rights to a reference, use a fresh slug and record the earlier ID in provenance.
- Include all permitted dependencies explicitly with repeated `--include`. Use `--base` to preserve subfolders. Pack or remap paths in a work copy, then reopen a fork with original paths unavailable. Check that a runtime asset does not depend on the library or the source machine. Verification checks files and hashes, not completeness, rights or visual quality.
- `candidate` means unproven in the destination. Mark known weaknesses `revise` and describe the defect. Reserve `approved` for evidence in a named build and role. Keep source revision, camera, style, units, skeleton or socket convention, observed limits and evidence path in notes as relevant. Revalidate on a new character, platform or camera.

## NVIDIA SimReady

For suitable real-world props, [NVIDIA SimReady Assets](https://huggingface.co/datasets/nvidia/simready-assets) offers USD packages. Search the local index first. Run `index` to create or refresh it when relevant and online. Only folder names and dataset information are cached. Search works offline.

```sh
python -B scripts/simready.py index
python -B scripts/simready.py search wooden crate --limit 4
```

Inspect the returned revision-pinned source and terms. For a suitable match, fetch only that package into a new directory. For example, this command allows up to 10 MB for the specified apple.

```sh
python -B scripts/simready.py fetch food_produce_apple_b01 ./work/apple --max-mb 10
```

The default cap is 128 MB. The tool checks the package license field, root USD, file sizes and listed checksums before publishing the working directory. Inspect any separate notices too. Preserve relative references, materials, payloads, metadata and notices. When archiving use the package directory as `--base` and include each dependency. For a large package, keep a pinned reference instead of copying it into every project.

The dataset card lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit the creator, retain supplied notices, link source and license, identify changes and respect applicable terms including no additional restrictions. Resolve any conflict before use.

Inspect units, orientation, collision, semantic labels and physical values in context. Replace unsupported shaders, test normals and LODs, adjust wear and light response alongside neighboring assets, and measure the result on target. A simulation asset may need extensive game work. Check hand placement through grip, load and release before accepting an interactive prop.

## Choose the tool by the test

- Use [Sculta, formerly Forma](https://github.com/wrong-nebula/sculta) when available for repeatable engineered shapes, controlled sections, fittings and cutouts. Keep the parameter source. Require exact, manifold solids for closed parts. Inspect open surfaces by their intended boundaries.
- For deforming bodies and faces, use a proven rigged source or an anatomy-led modeling path such as Blender. Test armor against the moving body. Code-driven garments can follow measured sections and shared seams. Give hair and clothing their own response after the underlying body reads.
- For a comparison, fix dimensions, silhouette, tolerance, segment count and export conventions. Reimport both files. Compare scale, normals, volume if closed, UVs, vertex splits, file size and editing cost. Use the same camera, renderer and material, then test native materials separately. Time repeat runs including tool startup and export separately from art and cleanup. A speed result on a rigid shell cannot select a human animation pipeline.

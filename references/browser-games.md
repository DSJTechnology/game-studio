# Browser game builds

Use the [repository list](https://x.com/de1lymoon/status/2135852493686894711) as alternatives. Start with the current engine. For a new game, pick the simplest approach that can prove the main action, target device and art direction in a production bundle.

## Read the project before adding libraries

Run the [environment inventory](engine-selection.md#inspect-the-machine) at the game package root. For selected packages, `js_packages` reports declaration sections, local versions and peer ranges. `installed_js` means a local manifest exists. Check `unreadable_manifests`. Hoisted, nested and Plug'n'Play dependencies need the workspace's package manager to confirm actual resolution. Check the lockfile, build entry point and imports. A tool used by an editor or old demo can be irrelevant to the shipped game.

Verify peer ranges and duplicate runtimes before upgrading. For instance, in an npm Three.js project run `npm ls three --all` and inspect the selected add-ons' peer requirements. Prefer a compatible add-on for the project's existing renderer or omit an optional effect. Keep compatible versions locked. Avoid forcing a broken dependency tree. Check the licenses of libraries, decoders and bundled assets separately.

## Choose one foundation

| Need | Starting point | Check before scaling |
|---|---|---|
| Custom 3D scenes and controls | [Three.js](https://github.com/mrdoob/three.js) | Own simulation, camera, collision, loading and game states. Use loaders from the same release. |
| Integrated 3D engine features | [Babylon.js](https://github.com/BabylonJS/Babylon.js) | Try built-in camera or mesh collision for navigation. Prove any required [physics plugin](https://doc.babylonjs.com/features/featuresDeepDive/physics/usingPhysicsEngine) and assets in the export. |
| Entity and component based web 3D | [PlayCanvas](https://github.com/playcanvas/engine) | The engine runs locally. For its [built-in rigid bodies](https://developer.playcanvas.com/user-manual/physics/physics-basics/) check Ammo loading and collision components. |
| 2D scenes, input and gameplay systems | [Phaser](https://github.com/phaserjs/phaser) | Try Arcade for simple boxes and circles, Matter for rotated shapes or joints. Keep interacting bodies in one [physics system](https://docs.phaser.io/phaser/concepts/physics). |
| Custom 2D rendering with existing game logic | [PixiJS](https://github.com/pixijs/pixijs) | Prove atlas sampling and draw cost. Supply the simulation and state transitions. |
| Existing [Godot](https://github.com/godotengine/godot) project | Its supported [web export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_web.html) | Check the pinned version's language, renderer, WebAssembly, threading and hosting constraints before promising browser delivery. |

## Add only what the first interaction needs

- **Physics.** Start with the active engine's solver or simple queries. For custom 2D or 3D simulations using [Rapier](https://github.com/dimforge/rapier), await [WebAssembly initialization](https://rapier.rs/docs/user_guides/javascript/getting_started_js/) before spawning bodies. The compat package embeds WASM and still needs initialization. Consider [cannon-es](https://github.com/pmndrs/cannon-es) for JavaScript-only 3D. Test [moving obstacles and near misses](gameplay-and-progression.md#prove-fast-movement-and-contact). Check the selected version's [CCD behavior](https://rapier.rs/docs/user_guides/javascript/rigid_body_ccd/) against both fixed and moving targets.
- **React.** Use [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction) when React should own the Three.js scene. Check React, Fiber and Three peer versions. Add individual [drei helpers](https://github.com/pmndrs/drei) as needed. Use the existing frame loop. Keep per-frame transforms out of component state. Verify remounts leave one listener and one simulation.
- **Effects.** First capture a baseline. For [postprocessing](https://github.com/pmndrs/postprocessing#tone-mapping) on Three's WebGLRenderer, use one composer, supported high-precision buffers for HDR, renderer NoToneMapping, one late ToneMappingEffect and sRGB output. For WebGPURenderer use the pinned Three release's [native pipeline](https://threejs.org/docs/pages/RenderPipeline.html), including when that renderer falls back to WebGL. Render once through the chosen pipeline. Compare individual effects at matched exposure and camera with HUD visible. Keep them only when clarity and [frame cost](environments-and-rendering.md#prove-each-cost) hold up.

Serve the production directory on loopback under its intended base path. Cold-load with an empty cache and inspect failed requests, duplicate modules, shader errors, missing decoders and unexpected external dependencies. Load a real asset, take control, collide, pause, resume and reset. Verify the actual renderer and test the promised fallback. Continue through the whole game once this path works.

# Environment art and real-time rendering

## Compose the playable space

Begin at the player camera. Establish the route, scale anchor, focal landmark, danger areas and navigable surfaces. Walk the intended path with normal movement limits and inspect corners, elevation changes, restricted sightlines and alternate approaches. Tune collision and traversal before decorating.

Build a coherent kit of structural forms and materials with compatible seams, architectural logic and scale. Vary silhouettes, age, color and density. Group detail where people, weather and play would leave traces. Use terrain contours, drainage, exposed rock, layered ground cover, paths and believable vegetation distribution where appropriate. Break texture repetition with large-scale variation and smaller surface detail. Preserve deliberately quiet space around interactive silhouettes.

Make distant landmarks recognizable at approach, provide midground depth cues and ground nearby actors with contact and local light. Keep scenery and characters in the same perspective, value range and level of finish. A beautiful backdrop with unrelated low-detail buildings fails this test.

## Build the rendering pipeline in dependency order

1. **Color and scale.** Verify exposure, linear lighting, color texture decoding, output transform, texture density and world scale. Avoid double tone mapping or applying display gamma twice. Keep the HUD legible after composition.
2. **Surface response.** Compare matte, reflective, wet, painted and emissive materials in neutral light. Check normal tangents, roughness and metal masks. A shared shader family should still express different physical surfaces.
3. **Light and contact.** Motivate a key source and environment fill. Use a suitable HDR environment, sky, probes or baked indirect light. Match reflections to the surrounding scene. Inspect contact shadows, bias, shadow distance, softening, leakage and disconnected feet. Use ambient occlusion selectively.
4. **Depth.** Layer foreground, midground and silhouettes. Tune aerial perspective, height fog, scattering, light shafts and weather to the world. Check distant routes and hazards after each change. Preserve the graphic hierarchy for stylized work.
5. **Final image.** Set tone mapping, black levels, highlight roll-off and controlled color grading against the concept. Add subtle bloom only to justified highlights. Compare AA options in motion. Inspect history trails on particles, thin details and moving silhouettes. Use velocity blur only where motion vectors, readability and target performance support it. Keep it adjustable. Keep action and HUD clear of unnecessary depth of field.

## Prove each cost

Start from the same camera route, exposure and time of day. Compare before and after captures, CPU/GPU times and memory at ordinary and peak load. Judge legibility in motion as well as a still frame. Keep improvements the player can see. Prioritize discovery, silhouette and grounded lighting over expensive effects that obscure action.

If constrained, profile before optimizing. Use visibility culling, LODs, instancing, compressed textures, budgeted shadow casters, baked lighting, cheaper distant terrain and controlled particle overdraw where measured. Retest the worst view and loading transitions. Lower presets must preserve hazard cues and accurate collision. Revisit affected art if optimization breaks the look.

[Sucker Punch's environment decisions](https://blog.playstation.com/2025/10/23/ghost-of-yotei-tech-deep-dive/) illustrate how to spend the rendering budget on the game's particular needs.

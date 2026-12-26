# Concept artwork and visual continuity

## Make the first image before game code

Read the user's references for composition, mood, contrast, movement and proportions. Separate what is useful from incidental details. Preserve an existing game's recognizable art direction unless the assignment changes it. Use original designs for new work.

1. Generate an original, finished-looking gameplay image before writing game code, including prototype or scaffold code. Show a real decision in play from the player's exact perspective. Specify target aspect ratio, projection or field of view, camera height, angle, distance, subject scale, horizon, foreground occlusion, route, hazards, lighting, material detail and intended HUD or touch controls. For 2D use the actual viewport, sprite scale and playfield. For an existing game inspect its current view first. A title screen, asset sheet or cinematic close-up cannot stand in for the player view.
2. For new games and redesigns, [compare two interface directions](interface-direction.md#compare-two-directions-before-code) on that composition. Use real labels, lengths, icons and state changes. Preserve both images and make the selected version part of the benchmark. Then make visual concepts for major characters, creatures, vehicles, buildings and signature props before modeling them. A grouped sheet is useful for a related family. Include front, side and three-quarter views with common baseline, size reference, construction, articulation and material callouts. Show the back for chase cameras and a top projection for overhead games.
3. Choose a medium that supports the final art. For [pixel rigs](pixel-rig.md), code-draw a native-size silhouette, palette, separated parts and a few key poses as the concept sheet. Inspect these before building out the full rig. For other assets use appropriate included image generation, original vector studies or local drawing tools. Keep editable sources or prompts and outputs. Written prompts alone do not satisfy this stage.
4. Compare silhouettes at gameplay size, reduce to grayscale to check value separation, and resolve inconsistent proportions, lighting, perspective and attachment positions. Choose one coherent direction and carry it into every asset brief. Keep the preferred keyframe alongside a real capture for review.

Save the first image as a durable local file. Open it at play size, fix impossible sightlines or unreadable goals and preserve the accepted version before implementation. Use included image generation where available. If unavailable, create and render an original, detailed illustration or layered mockup with available art tools. Keep art authoring separate from game code. If no permitted route can produce and inspect an image, continue design and other independent work and state the blocker. For a resumed production, reuse the inspected benchmark. Create additional views for substantially different modes.

## Match the real camera repeatedly

Record the intended scene, action, camera, aspect ratio, HUD state, lighting and a few observable targets beside the image. For example, the glider spans roughly a third of the view, the next gate clears the wing and the brightest rim belongs to the hazard. Replay that moment from the normal camera at baseline, asset proof, major milestones and release. During each [quality cycle](quality-cycles.md), compare the affected gameplay against the target and the prior build. Capture the anchor view too when the affected scene differs materially.

Open the actual images side by side. Identify the largest gap in composition, silhouette, depth, surface detail, contrast, motion readability or UI. Change the responsible system and recapture. Preserve the original image when design evolves. Record justified departures such as a wider camera for accessibility. Never lower the target silently, substitute concept art for gameplay evidence or trade away a fair response window to match an illustration.

## Record one compact style guide

- **Shape and scale.** Distinguish player, hazards, allies, traversable edges and decoration by silhouette and rhythm. Set a recognizable scale anchor. State how faces, hands, wheels or other expressive parts are exaggerated.
- **Surface and light.** Record palette swatches with roles, material families, roughness/edge treatment, texel density, key-light direction, shadow color, atmosphere and depth hierarchy. Choose a detail frequency that survives the intended camera.
- **World and interface.** Connect architecture, vegetation, equipment, icons, effects and type through a repeated motif with functional variation. Reserve the brightest or most distinct cues for the next meaningful decision. Check motifs against contrasting backgrounds.
- **Animation and sound.** Specify how the world moves and sounds, including impact weight, idle energy and which events deserve silence.

## Brief example

A storm ferry with broad ceramic fins, tensioned fabric and copper joints. Show the silhouette from the low aft chase camera with a person for scale. In the side study expose the hinge and show the fin's swept range. Keep the hull cool and matte, reserve warm highlights for stressed joints. Make the approaching wave distinct from the sky at thumbnail size. Carry the fin shape into the wind gauge and animate its hinge on a gust.

Do not paste a generated gameplay image over an interaction. Separate static backdrops from moving geometry, readable text, real controls and effects. Compare the integrated result at actual play resolution before expanding.

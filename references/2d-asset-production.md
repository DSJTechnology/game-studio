# 2D, illustration and hybrid production

## Set the screen contract

Choose a reference viewport, logical pixels per world unit, camera projection, layer depths, anchor point and maximum sprite size. Decide how framing adapts to wide, tall and small screens. Place a character, an interactive object, terrain and HUD at actual size in one concept composition. Assess silhouette, visual hierarchy, perspective, shared light direction and value contrast.

- **Pixel art.** Work on a consistent native pixel grid with deliberate pixel clusters and a shared palette. Use nearest filtering and integer scaling where feasible. Inspect camera movement for uneven pixel widths, texture crawl and seams.
- **Illustrated.** Preserve layered originals. Separate foreground, navigable plane, middle distance and background. Paint continuations beyond the camera edges for parallax. Keep sharpness and contrast highest near play. Match shadows, atmospheric depth and brush scale across assets.
- **Isometric or 2.5D.** Fix projection angle, ground footprint, anchor and occlusion rules. Sort by the contact point or depth as appropriate. Test walking behind a tall prop, crossing a ramp and aligning a projected shadow. Match painted light with dynamic objects.

## Prove one interactive asset

For a combatant with repeated turns, equipment changes or many actions, consider [rigging original pixel parts](pixel-rig.md). Compare a difficult pose with a hand-drawn frame at the intended pixel size. Pick the method that best preserves silhouette and readable motion. A virtual skeleton driving 2D art needs pose, projection and in-game checks. Reserve Blender mesh and skin validation for actual 3D geometry.

Use the style guide to produce one finished character or interactive family before multiplying frames. Build the poses that show the hardest action first. Check anticipation, contact, recoil and recovery at playback speed. For articulated work use intentional drawing, skeletal animation or rigged layers with believable joints. Avoid distorting a flat concept image to stand in for movement.

1. Define the baseline, pivot, facing convention, frame bounds, durations and collision relative to a stable origin. Keep contact markers with animation data.
2. Inspect actual delivered pixel dimensions, transparency, gutter widths, cell boundaries, frame counts and order. Generation can change the requested size or merge cells. Fix crops or regenerate bad cells. Never infer that an image is a valid atlas from its prompt.
3. Preserve source offsets when trimming transparent borders. Extrude edge colors and pad atlas cells for filtering and mipmaps. Inspect alpha fringes on light and dark surfaces. Regenerate atlas metadata and textures together.
4. Review the sheet and loop in-engine at native scale. Check the transition into and out of the action, foot sliding, frame-to-frame drift, occlusion and readable hitboxes. Check backdrop, actors, effects and interface as one composition. Save a capture, correct issues and proceed without routine sign-off.

## Check the atlas at import

Use the project's image decoder and atlas loader in a test. For a regular grid, the required width is `left + columns × cellWidth + (columns − 1) × gutterX + right`. Check height the same way using rows and vertical margins. Use decoded pixel dimensions. Treat any extra padding as explicit metadata. For packed atlases check each frame's positive rectangle against the decoded bounds and verify its pivot, source size, trim offset and rotation. Fail on missing animation keys, out-of-bounds crops or unintended overlaps. Distinguish intentional blank frames from empty artwork by checking alpha coverage. Visually compare the decoded sequence at runtime because bounds cannot reveal two poses painted into a single cell.

## Scale up and verify

Build modular tiles with matching seams, alternate edges, transitions and identifiable landmarks. Vary clusters, rhythm and negative space. Avoid texture repetition that implies false routes. Use style-matched states for buttons, selection, damage, rewards and disabled interactions. Keep essential text live and legible across languages and screen sizes.

Verify the complete flow on target input, including touch cancellation, overlapping hit areas, pinch or drag when relevant, focus loss and restoration. Review busy frames and low-contrast backgrounds. Measure texture memory, overdraw and batching on target.

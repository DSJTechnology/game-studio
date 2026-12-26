# Pixel characters driven by a 3D skeleton

Use when a character needs many actions, changes in facing or swappable equipment. The idea comes from [Hakimi Eiqbal's combat breakdown](https://x.com/hakimieiqbal/status/2135708835759210558). The workflow below is an original implementation. Keep hand-drawn key frames when they read better. A rig can drive hand corrections, runtime sprites or an offline atlas.

## Author art, pose and action together

1. **Draw the concept at native scale.** Start with the [player-view benchmark](concept-art.md). Pick the camera, pixels per character, a common ground point and a small palette with controlled outlines, shadows and accents. Sketch the full silhouette, windup, contact and recovery. Compare with the gameplay background before splitting the character. Render and inspect the pixel art. A standalone drawing tool can produce the concept without a paid service.
2. **Separate the parts.** Draw torso, pelvis, near and far limbs, hands, head, gear, hair and cloth as needed. Keep pixels under joints for overlap. Hide seams with purposeful cuffs, armor or folds. Mark shoulder, elbow, grip, blade tip and foot sockets. Preserve left/right asymmetry. Draw profile, back and foreshortened replacements for parts that lose readability on rotation.
3. **Build the pose in 3D.** Set a body root, then local joint offsets and rotations. Drive motion from planted feet and hips through the spine to the hand. Match arcs and weight transfer to the [move's timing](combat-design.md). Keep the foot planted during loading, lead the turn with intent and let hair or cloth follow through after the torso settles. For squash and stretch, use compressed or extended replacement drawings with adjusted joint offsets. Keep joint math continuous. Project orthographically and snap the final drawing to the native grid once.
4. **Choose delivery.** For a few fixed directions, bake approved poses with variable holds into an atlas. For procedural aiming or equipment, use the engine's skeleton and per-part drawing with the same pivots and depth convention. Use directional swaps and intentional draw-order changes as limbs cross. Avoid collapsing thin drawings edge-on. Redraw breakpoints, hands and faces or insert a deliberately authored smear where interpolation fails.
5. **Check the real encounter.** Play approach, attack, contact, miss, recovery, enemy response and movement again with controls. Review pose spacing at speed and frame by frame. First hide effects. Then restore tip-driven arcs, projectiles and impact accents. Verify clarity on dark and light terrain, all supported facings and during camera movement. Look for sliding feet, detached weapons, vanishing limbs, popping layers, doubled outlines, jitter and dirty alpha. Fix anchor, pose or drawing before adding effects.

For directional sprites sweep through neighboring directions both ways during a stride and a reach. Hover near direction boundaries. Preserve the loaded foot, animation phase, weapon hand and readable intent on rear diagonals. Fix flicker without making deliberate turns feel delayed.

## Optional offline baker

Use the bundled `scripts/bake_pixel_rig.py` as a Python 3.10+ library. No third-party dependencies. It projects hand-coded pixel layers on a hierarchy of 3D joints using nearest sampling and per-pixel depth. It produces flat sprite frames. It does not generate unseen surfaces, a skinned mesh, gameplay collision or motion design. Use an engine-native pipeline if one is already suitable.

For a complete working example see [Kestrel](../assets/kestrel.py). Run the following in a scratch folder and open the resulting preview. Step through its eight poses, track `foot` to inspect ground contact and `tip` to see the blade arc. Use the hierarchy and timing pattern for new work. Design the character and moves for the actual game.

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
python -B "$studio/assets/kestrel.py" ./kestrel-review
```

Here is a minimal working recipe for a hinged metal arm. Replace the drawings, poses and timing with the project's own. Save the recipe with the project art sources. Pass the skill's scripts directory and a **new** output folder as arguments.

```python
from pathlib import Path
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from bake_pixel_rig import Pose, bake

palette = {"k": "#172438", "b": "#387FA1", "h": "#AAEEF0", "g": "#F7AC41"}
arm = (".kkkkkkk.", "kbhhhhhbk", "kbbbbbbbk", ".kkkkkkk.")
head = (".kkk.", "kghgk", "kgggk", "kgggk", ".kkk.")
frames = []
for ticks, turn, sweep in [(5, -22, -65), (2, 0, -15), (1, 14, 20), (6, 12, 38)]:
    p = Pose()
    p.joint("shoulder", angles=(0, turn, sweep))
    p.paint("shoulder", arm, pivot=(1, 2))
    p.joint("grip", "shoulder", offset=(7, 0, 1))
    p.paint("grip", head, pivot=(2, 2))
    p.joint("tip", "grip", offset=(2, 0, 0))
    frames.append((ticks, p))
bake(sys.argv[2], palette, frames, size=(20, 24), origin=(5, 12), columns=4, tick_rate=60, preview=True)
```

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
python -B ./arm.py "$studio/scripts" ./arm-review
```

- `Pose.joint(name, parent=None, offset=(x,y,z), angles=(x,y,z))` adds a joint after its parent. Offsets are in parent space. Rotations are local X, then Y, then Z in degrees. X points right, Y down, positive Z toward the viewer. Z rotation is clockwise. `pose.point(name)` returns continuous XYZ relative to the pose origin.
- `pose.paint(joint_name, rows, pivot=(x,y))` places an equal-width grid on a joint's XY plane. The first pixel center is (0,0). Dots are transparent. Every other character maps to a `#RRGGBB` color. Nearer depth wins. At equal depth the last drawing wins. Thin features may vanish at steep angles. Switch drawings or use a separate facing joint before a part turns edge-on.
- `atlas.png` has a one-pixel transparent border per cell. Import with nearest filtering and no mipmaps. Read `atlas.json` for `tick_rate`, `duration_ticks`, common `origin` and ordered frames. Select by `start_tick` and `duration_ticks`. Each `rect` is atlas X, Y, width, height excluding padding. Joint XY positions are snapped pixel centers **inside the cell coordinate system** with depth in Z. Subtract `origin` for local offsets and flip X offsets consistently when mirroring. Use these marks for presentation, and use the simulation for hit resolution.
- Set `preview=True` to emit a self-contained `preview.html` alongside the atlas. Open it locally, scrub individual poses, track a named joint and compare native size against a scaled view. The preview uses the installed skill's template. No server or dependencies are needed. Keep review HTML out of shipping content.
- Keep the source rig and drawings. Review the decoded atlas and actual runtime poses at native and integer zoom. Compare the same action at different render rates. A single finished character in a real exchange is the internal proof. Continue the rest of the requested game without an approval stop.

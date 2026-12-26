# Make a playable human convincing

Use the hardest visible human in a character-led game. Fit the style and camera. A photoreal face matters less under a sealed helmet than a convincing change of balance. Before expanding the cast, show a specific person walking, noticing, deciding and acting in one continuous take. Keep [the same identity across scenes](character-scenes.md).

## Match the body to the performance

1. **Measure.** Establish height, shoulder and hip widths, elbow and knee levels, grip, foot length and helmet or hair clearance in aligned front, side and rear drawings. Use a common floor and lens. Overlay corresponding renders, including the back view. Resolve conflicting drawings by checking reach and balance in three dimensions. For a code-built character, keep the measurements, cross-sections, rest axes and seam landmarks editable. [Andrew DiZenzo’s character study](https://github.com/andrewtdiz/anime-pilot) shows this approach in TypeScript. Create original designs and check rights separately for reference images.
2. **Pose before dressing.** Establish a continuous deformable body or a proportionally coherent underlayer. Check shoulder elevation, twist through the arm, hip flexion, knee compression and a planted lunge. Coordinate shoulder blade motion with reach. Match thumb opposition and finger pressure to the grip. Test both extremes and the halfway blend. Fit rigid plates and soft folds around the moving joints. Check overlaps from underneath the arm and behind the knee. Remove hidden geometry only after those tests.
3. **Record the task.** Choose a cleared performance with the right intent, equipment, hand dominance and pace, or key poses from an observed safe equivalent. Generic unarmed motion can provide a timing reference. Re-author load-bearing shoulders, forearm, grip and trunk for armed travel. If available, evaluate [Kimodo SOMA RP](https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2) as a candidate for constrained motion. Verify the particular model's terms and local feasibility first. Check prop contact, sliding and collisions on the target rig yourself. Do not assume generated motion understands the scene.
4. **Make weight legible.** Start with the loaded foot. Let the pelvis initiate a turn, ribs counterbalance, and the elbow absorb the weapon's inertia. Set travel carry, guard and attack as distinct poses. Keep the point clear of the ground, thigh and companions at every stride and slope. Use both side and player cameras. A pose that looks controlled from behind may point too far forward in profile. Preserve input response and cancel rules.
5. **Give the person a thought.** Stage one ordinary action twice. A hungry traveler looks at an apple, adjusts the grip before biting, then swallows. On hearing danger, the eyes move first, the hand checks and the unfinished bite affects how the prop is put away. Show jaw and lip contact when close. With a helmet, carry the change through head angle, breath, weight and hand tension. Trigger sound at actual contact. Interrupt and retry without duplicating the object or effect.

## Isolate what improved

Hold rig, camera, speed and foot paths fixed while changing carry. Then hold the winning pose fixed while tuning acceleration, plant and turn. Keep one movement owner and use [the contact checks](motion-direction.md). Inspect prototype clips without loose cloth, particles, camera kick or sound. Restore them and inspect the exported character on the real route. Keep both views. Studio previews cannot prove control response or gameplay.

For weapon-led games supporting the following actions, use [the armed hero review](quality-cycles.md#real-time-release-evidence). A compact test might take twelve seconds. Lengthen it for slower characters or split it across honest takes.

| Action | What a fresh reviewer should see |
|---|---|
| Deliberate walk and normal jog | Show actual inputs separately, including a slow modifier or analog range where present. Compare the support foot, loaded hip, grip and silhouette across strides. |
| Brake, reverse and enter guard | A perceived threat changes the performer's gaze, support leg, chest and weapon position. Steering remains responsive. |
| Connect and deliberately miss | The same commitment meets resistance in one take and carries through in the other. Show who drives the swing and the earliest controlled follow-up. |
| Receive a blow | Damage interrupts the named player's pose. Show force direction, balance loss, brace, skid or catch and regained steering. Check the frame before any hit stop, the hold, and the first moving frame. An enemy flinch cannot satisfy this test. |

Have an unbriefed reviewer identify the loaded side, intent, contact and recovery at normal speed, then play the reversal. Ask what gave each away. Repair the earliest failing stage and replay. Preserve evidence of input, source motion, in-engine result, critique and unresolved limits. If the premise lacks any of these mechanics, use only applicable character and action checks. Never add gameplay just to satisfy a template.

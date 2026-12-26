# Make physical sounds follow the action

Use for recorded game effects, especially water, footsteps, tools, fabric, doors and repeated impacts. [Jarodactyl's rowing example](https://www.tiktok.com/@jarodactyl/video/7722638817622002975) shows how to choose a plausible recording, locate it at contact and vary repeated performances without losing synchronization.

## Find a convincing source quickly

- Describe the **action, material, force, scale and perspective**. For a wooden oar in a still lake, search for a close canoe paddle pulling through quiet water. A waterfall has the right material and the wrong motion.
- Check the project's recordings and the user's authorized files first. Next try an original field recording with clear reuse rights, such as a verified CC0 item on Freesound. Check the individual item's terms, the redistribution rights for source files and the actual audio for voices, music, wind, clipping and unrelated knocks. Keep creator, title, URL, license and edit notes. Do not lift sounds from reference videos.
- If the exact sound is unavailable, choose a physically similar recorded action. Avoid spending the production run hunting for a perfect match. Work on event timing while sourcing. Use Sound by default if a new effect must be generated. Ask for isolated takes with clean separation, matching perspective, no speech, no music and no background bed. Listen before accepting.
- Separate causes you need to control. A paddle splash, hinge creak, hull slap and lake ambience should not repeat as one recording. For an invented creature, combine recognizable textures such as leather strain and a heavy footfall with a distinct authored accent. Keep each layer only if muting it removes something useful.

## Prepare takes

Choose several genuinely different clean performances from the same sound family. Start with four to eight for a frequently repeated action when available. Keep the untouched source. Mark the meaningful onset, sustained body and decay of each take. Trim dead time and unrelated tails. Avoid hard cuts. Monitor the mono fold-down for cancellation before committing to point-source clips. Keep wide ambience separate.

The optional `scripts/prepare_foley.py` helper edits a local recording with Python and FFmpeg. Use for mono point sources. It writes 48 kHz 16-bit PCM WAV files and `bank.json` with cut times, edits and measured levels. It does not choose takes, detect contacts or verify licensing. Save a cut list such as this one for two strokes from [Danjocross's CC0 kayak field recording](https://freesound.org/people/Danjocross/sounds/503208/). Times are seconds into the high-quality MP3 preview. Remeasure when the source changes.

```json
{
  "author": "Danjocross",
  "title": "Paddling a Kayak.wav",
  "source": "https://freesound.org/people/Danjocross/sounds/503208/",
  "license": "CC0 1.0",
  "takes": [
    {"start": 7.10, "end": 8.08, "fade_in": 0.082, "fade_out": 0.175},
    {"start": 10.10, "end": 11.07, "fade_in": 0.100, "fade_out": 0.165}
  ]
}
```

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
python -B "$studio/scripts/prepare_foley.py" ./kayak.mp3 --cuts ./cuts.json --out ./paddle-takes --highpass-hz 95 --target-dbfs -27
```

Choose a fresh folder. The high-pass filter is off by default. Use it only for unwanted rumble. Defaults are −24 dBFS per-take RMS and a −6 dBFS sample peak ceiling. The peak limit takes priority. Group soft and hard impacts separately to preserve dynamics. Match perceived levels by ear and leave headroom for overlapping voices. Keep the script, cut list and credits outside runtime loads.

## Connect sound to movement

| Event | Trigger and emitter | Variation that preserves meaning |
|---|---|---|
| Rowing | Fire once as each blade crosses into water. Use that intersection for the splash, follow the blade only for submerged drag and release on exit. | Pick different water pulls for the blades. At fixed speed start with constant pitch. Only add a small level change if needed. |
| Footstep | Confirm a planted foot has ground support. Use the contact point and actual surface. | Choose the surface and gait bank first, then vary takes. No footfall during a jump or slide. |
| Strike | Fire the swing at weapon motion, then impact only on confirmed contact. Use the resolved hit point. | Material and force determine the take. Keep the initial crack. Misses retain the swing only. |
| Drag or rolling | Start on moving contact, update with relative speed, fade out on separation. | Vary the loop entry within a steady region. Crossfade surface changes without duplicating loops. |

- For each action and material, shuffle the eligible takes and prevent immediate repeats across refills. Share history across pooled playback voices. If two blades strike together, choose distinct takes when possible. With one take, allow reuse. Never delay an event trying to find another sample.
- For smooth water **only when there is enough steady material**, try a source offset of 0–200 ms and a 100–200 ms fade at each edge. Shorten these to fit the stroke. Skip random seeking for a distinctive onset. A later position within the file is different from starting the sound late. Pre-trim short effects and play from the start. Avoid applying the same fade twice.
- Let force and speed drive changes first. If repetitions still feel mechanical, try ±1 dB and at most about ±2% playback rate as starting values. Avoid arbitrary pitch changes on a steady action. Keep urgent cues stable. Audio variation must never change input timing or the simulation's random sequence.
- Reuse decoded audio. Give each playing contact a world-space voice that survives the next one. Route the sound through attenuation and the active listener. Two blades on the same side of a turned camera should sound on that side. Leave short impact tails where they occurred. Stop or fade continuous voices when their cause stops. Cap simultaneous voices and preserve critical warnings.

## Engine shortcuts

- **Godot** · Share an [AudioStreamRandomizer](https://docs.godotengine.org/en/4.7/classes/class_audiostreamrandomizer.html) with no-repeat playback across pooled [AudioStreamPlayer3D](https://docs.godotengine.org/en/4.7/classes/class_audiostreamplayer3d.html) nodes. Place each at the world contact. Use a separate resource for a different material.
- **Web** · Reuse decoded buffers and create a fresh source for each event. [start(when, offset, duration)](https://developer.mozilla.org/en-US/docs/Web/API/AudioBufferSourceNode/start) separates the audio clock from the offset. Use a gain envelope and a listener-relative panner. Unlock on a user gesture.
- **Unity** · Use manual triggers and shuffle in [Audio Random Container](https://docs.unity.com/en-us/engine/6000.0/manual/audio/random-container/ui). Place 3D sources at contacts. Container offset controls spacing between triggers. For sample seeking use a direct clip.
- **Unreal** · Use [MetaSound Random Get](https://dev.epicgames.com/documentation/en-us/unreal-engine/metasound-function-nodes-reference-guide-in-unreal-engine) with shared history and one previous selection excluded. Feed the wave player and place the emitter at the resolved impact point.

## Listen before expanding

Compare a fixed recording against varied takes at the **same cadence, position and approximate loudness**. Then compare centered and spatial playback separately. Listen through at least a dozen repetitions with effects isolated, then with the full mix. Check the onset against visible contact and the tail against the next action. Turn the camera, change distance, miss a stroke, stop abruptly, pause, resume and restart. Check headphones and mono playback. Reject clicks, identical double triggers, aimless pitch drift, obvious looping and a sound following the wrong object. Recheck on the actual target. Document when listening or device testing was unavailable.

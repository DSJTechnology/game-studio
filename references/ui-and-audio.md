# Interface and audio direction

## Interface as part of play

Use [live scene direction](character-scenes.md) for character conversations and in-world shops. Keep speakers, reactions and gestures visible behind the text. Check [party targeting and effect visibility](party-rpg.md#read-and-control-a-healers-party) when allies are a central part of play.

Implement the [chosen interface direction](interface-direction.md). Keep time-critical information easy to locate, situational cues close to their subjects and detail available on demand. Let intentional quiet moments stay quiet. Protect the player's view of faces, routes, hands, projectiles and impact zones.

- Build a project-specific set of type, symbols, focus marks and transitions. Prove one complete interaction from rest through selection, commit, interruption and recovery. Apply its visual rules across screens while adapting the layout to each task.
- Make title, setup, loading, play, pause, options, results, retry and credits feel continuous. Remove unreachable and inert controls. After navigation or closing a dialog, restore a sensible focus and suppress click-through. Confirm destructive save operations.
- Pair color with shape, text or animation. Test at small size and in grayscale. Provide readable type and contrast, usable focus indicators, separate audio levels, and appropriate motion, camera, subtitle and input options. Persist settings.
- Use input-specific hints that update when devices change. Check keyboard focus, gamepad navigation, touch reach, multi-touch, dragging out of bounds, safe areas and interrupted pointer capture as applicable. A phone interface must leave an unobstructed view between the player's thumbs.

Review a still from peak action at actual target resolution. With the HUD enabled, identify the player, current goal, immediate threat, impact zone and available response. If a label hides the enemy or time-critical action, correct the layout. Compare with a HUD-free capture for composition only.

## Sound as information

Build a cue list tied to real events. Assign each a source, timing marker, spatial location, priority, variation, repetition limit and mix bus. For physical sounds such as footsteps, water, cloth and impacts, start with [recorded Foley and spatial playback](foley.md). Prefer authorized recordings of the actual material and motion. Use the Sound plugin by default for any new audio generation, including effects, ambience, speech and music. If generation is unavailable, preserve silent behavior for missing cues and flag requested audio that could not be delivered. Keep editable sources and credits.

- Give the signature action a distinctive attack, body and decay. Use separate cues for success, failure, unavailable abilities and imminent danger. Keep short UI interactions consistent.
- Layer location ambience, moving details and music that reflects tension, recovery and resolution. Crossfade or transition on meaningful state changes. Test looping seams, pause and restart.
- Prioritize danger by urgency, distance and whether the player can see its source. Limit redundant sounds and duck competing layers. Avoid abrupt volume jumps, clipping and stacked loops. Pair critical sound with an appropriate visual or haptic cue.
- In a web build unlock audio on an intentional gesture and resume correctly after backgrounding. Check mute, saved volumes and device changes. Ensure restart never duplicates playback.

Listen from the real camera at default settings. Isolate effects, restore the normal mix and compare. Test a nearby hit, miss, distant impact, simultaneous attacks, a cast and interruption, speech and a busy encounter where applicable. Record timestamps and identify the source by ear. Check the listener, import, spatial attenuation, voice limits, event suppression and masking if a hit vanishes. Avoid a shared cooldown that silences unrelated actors. Test silent play for missing information. An added soundtrack, a wave file audition or a nonempty audio stream cannot establish live mix quality. If listening is unavailable mark it unverified.

[Housemarque's audio approach](https://blog.playstation.com/2026/10/27/the-sound-of-saros-building-an-audio-identity-for-carcosa) is a useful reference for prioritizing cues.

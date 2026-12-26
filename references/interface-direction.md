# Interface direction

Read this with [concept art](concept-art.md) at the start of a game or interface redesign. Keep a sequel's deliberate conventions and the user's requested layout. For a focused fix, inspect the surrounding interface and verify the affected states. Reuse input handling, navigation, accessibility and save logic freely. Start the visible design for an unrelated game from its own world and player decisions.

## Find the visual language in the game

Watch the scene with the interface hidden. Describe the player's role, the question they must answer, the time available, where they look and what their hands are doing. Decide what the scene already tells them. For each missing signal, choose when it appears, where it belongs and when it can disappear.

- **Place.** Could an object's pose, wear, sound, signage or changing outline answer the question? Use a stable screen cue when the object could turn away, fall behind cover or leave the camera. Provide an accessible equivalent for essential information.
- **Pace.** Use stable positions for simultaneous comparisons under time pressure. Let slower play support handling a record, examining an item or stepping into a conversation. Keep frequent actions direct. Give deliberate menu navigation real focus, back and cancel behavior.
- **Identity.** Pull graphic details from two specific sources in the art, such as a local printing method and the character's tools, or the sport's markings and motion. Give each a job. A cut in a sail can indicate wind direction. A rank stripe can grow as a combo builds. A gallery-like game might use quiet alignment, generous spacing and precise movement with almost no framing.
- **Restraint.** Name an element to omit and why. Watch for a recurring corner title plaque, opposite utility cluster, bottom prompt, central stack of cards, dark translucent panels and thin accent borders. Keep any conventional placement that wins on familiarity, safety or scan speed. Avoid forcing every menu into a fictional object.

Write a short direction in the project brief. Specify type hierarchy and numerals, icon silhouettes, edges and spacing, color roles, focus and disabled marks, motion and sound timing, and the words this player would use. Tie decisions to real references from the project. Share the selected image and these rules across contributors.

## Compare two directions before code

1. Pick a frequent or difficult interaction. Freeze the same camera, information, device, scene and instant for both candidates. Use a believable busy state with a choice and a consequence. Where text and counts exist, use real values. A racer can compare braking cues on the road with cues on the steering wheel at speed. Keep a deliberately clear view free of extra labels.
2. Produce two **viewable images** on that composition using separate concept layers, artwork or vector mockups. Change information grouping, eye path or where the action happens, plus how the player acts or sees the result. Palette swaps, different typefaces on the same boxes and written ideas alone fail. In a HUD-free game, compare ways the world signals the decision or use its principal menu. Keep required control mappings intact.
3. Open both at play size and as thumbnails. Trace what the player notices first, their next input, how they know it worked and what the display hides. Reject unclear, inaccessible or slow options. Among the usable ones choose the strongest connection to this world. If both fail, draw another. Record the choice and the concrete reason the other lost. Proceed without a routine vote.
4. Save the selected player view as the benchmark. Keep the alternate for comparison. Before scaling, build the winning interaction with live text, real icons and normal input. Check one different screen in the same game. A detailed trade view and a sparse combat view can share linework and focus behavior while arranging information differently.

For an established interface that must stay compatible, compare a study of its current design with a focused alternative on a real problem. Keep design studies separate from actual baseline captures. In a party RPG keep familiar target positions while comparing ways to show an expiring effect or cast commitment. Preserve the existing benchmark and the strongest conventions. A resumed build with a recorded decision can reuse that work.

## Same question, different play

Consider “Who needs my attention?” These are examples of the reasoning. Derive fresh answers for each project.

| Player and timing | What the player sees and does | Why it fits |
|---|---|---|
| A healer has a second to prevent a collapse | Fixed, aligned ally vitals echo the sanctuary windows. A broken pane marks danger, a moving arc identifies the pending recipient. Hover or focus an ally without losing the enemy. | Instant comparison matters more than following floating labels through a crowd. |
| A railway clerk can take time matching a parcel | The destination is printed on a punched claim ticket. Pull the matching shelf tab, then see the ticket stamped and filed. | The document carries the clue and visibly records what changed. The goods stay visible. |
| A pilot banks through a gate | Course paint continues along the correct exit. A turn chevron rides the horizon, then fades when aligned. | The cue lives along the scan path and leaves the vehicle and landing zone unobstructed. |

## Check crowded layouts

Exercise the most crowded scene while moving. At the smallest supported viewport, normal and enlarged text, and relevant aspect ratios, combine long names, rapid value changes, multiple effects, queued input, tooltips and alternate bindings. Test scrolling and screen edges. Reserve space for frames, borders and focus rings. Reflow or prioritize secondary detail before sacrificing the player's view of imminent danger. Move displaced world labels with a clear connection to their owner.

For dense interfaces collect actual post-layout bounds after fonts and transitions settle. Repeat at peak overlap. Compare the live scene with its input targets. Use engine layout assertions or [check_ui_layout.py](../scripts/check_ui_layout.py). Run `python -B "$studio/scripts/check_ui_layout.py" ./review/layout.json` with `$studio` set to the skill directory. Example data shape for a single test state follows. Replace the values with measured ones.

```json
{"cases":[{"name":"party-large-text","viewport":[1280,720],"items":[
  {"id":"first","group":"frames","rect":[360,520,128,48],"hit":[360,520,128,48]},
  {"id":"second","group":"frames","rect":[496,520,128,48],"hit":[496,520,128,48]},
  {"id":"name","rect":[368,524,108,22],"clip":[364,520,120,26]}
]}]}
```

Use one screen coordinate system and `[x,y,width,height]`. Include border extents in `rect` for peer frames. For text use its full pre-clipping extent and containing `clip`. A case can specify a `safe` rectangle. Visual peers in the same explicit `group` must be disjoint. All supplied `hit` rectangles are compared together unless intentionally separated by `hit_group`. Keep active competing controls in the same group. Resolve violations, then click or focus both sides of each seam. The tool cannot detect omitted elements, judge legibility or prove correct input routing.

## Test the design in play

Run these checks at first integration and on the packaged build. Open captures and watch the interaction at normal speed.

1. **Could it belong anywhere?** Hide logos and proper names. View the UI layer on neutral ground or squint at thumbnails. Compare with a prior unrelated project when available and appropriate, or imagine transplanting it into an incompatible genre. If the same hierarchy, frames and behavior would work unchanged after relabeling, revisit the grouping, interaction or feedback. Recoloring leaves that problem intact. Keep proven usability patterns and deliberate family resemblance.
2. **Does it belong here?** Restore the scene. Compare the chosen study, live play with the HUD on and off, and a different task such as a shop, pause or result. If the board itself is the interface or the game has no HUD, compare quiet and busy states instead. Check the visual hierarchy at rest and during a transition. Does the world's graphic language survive the export? Does a new screen suddenly look like a different product? Correct generic defaults, disconnected fonts, stock controls and competing emphasis.
3. **Can a fresh player act?** Show the normal scene without a walkthrough or your conclusions. Ask a fresh reviewer what they control, what needs attention, which input they would try and how they know the outcome. Have them attempt it. Record confusion, wrong targets and missed feedback. Repeat on the busiest background at the smallest intended size with the real input device. Test long labels, large type, non-color cues, focus, interruption and return. Apply [input and accessibility checks](ui-and-audio.md). Disclose a self-review if no independent reviewer is available.
4. **Can they find the less obvious controls?** Ask for a result without supplying the shortcut. Check marks, predictions and disabled states by hover, focus or touch. Require a visible route to remapping and the actual [loadout change](items-and-loadouts.md) when relevant. Preserve selection after cancellation. If a player has to guess what a stripe means, introduce the cue at first use and replay.
5. Fix the most consequential problem and replay the same route. Keep the alternatives, matching in-game view and second state in the [quality review](quality-cycles.md#keep-evidence-and-a-resumable-log). Describe the specific evidence for fit, what the reviewer could infer and the result of any correction. File checks cannot judge taste or usability.

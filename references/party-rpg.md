# Party RPGs and support combat

Use when the player relies on a persistent group of companions. These defaults suit deliberate, party-based adventures. Apply healer-specific mechanics to matching briefs. Preserve a different explicit premise, party size, pace or input scheme.

## Build one complete outing first

For a party RPG with characters, conversations, a hub and loadouts, initialize the [production log](quality-cycles.md#keep-evidence-and-a-resumable-log) with `--init --party-rpg`. Add relevant scenes individually for a different subset. Use [story and voice direction](story-and-voice.md) before staging a single exchange.

Prove a compact slice spanning [a working hub and staged conversation](character-scenes.md), departure through the world, traversal, more than one encounter, a recovery decision, a boss or consequential objective, a return and a changed relationship. Test this before multiplying rooms, loot or party members. Continue into the full requested chapter or campaign.

- In a guild-based adventure, connect distinct functional rooms. Put a bed or appropriate recovery point in personal quarters, a roster interaction in the common room and an expedition at an actual exit. Make destination, readiness and return routes clear. In a suitable third-person PC game reserve Space for jumping. Check takeoff, landing, slopes, ceiling clearance and camera collision.
- Build a place with a history and spatial logic. Link multiple enemy groups through sightlines, patrols, ambush risks, optional objectives, quiet exploration, a shortcut and opportunities for conversation. Give players room to plan a pull or recover. Avoid a sequence of identical fight rooms separated by reward cards.
- Let a disputed discovery lead to a conversation. One companion may approach, another interrupt or react later. Let the decision affect a later tactic, trust, access or assistance. Communicate the human consequence before presenting its mechanics. Preserve choices, gear, relationships and quest state across returns and reloads.
- Label the return route distinctly from progress, show where a shortcut goes and reorient the player after a cut or detour. Test turning around after a fight. Use landmarks, signs or a discovery map when helpful. Preserve rewarding alternate paths.
- If reserves exist, approach one, inspect role and personal skill, choose who leaves, cancel, then confirm. Swap back after a save. Preserve personal possessions, progression, trust and story flags by actor identity. Test a scene with each plausible replacement. Exclude absent speakers, stale orders and duplicate actors.

## Companions with individual intentions

Give each companion a goal, temperament, preferred distance, tactical role, perception and priority rules. Plan toward useful local positions. A travel formation supplies soft destinations. Let companions hold a satisfactory position through small leader movements. Use different thresholds to start catching up and to stop again. Stagger departures, yield at doors, inspect surroundings and rejoin by a safe path. Rotate the camera, trace a small circle, reverse, idle, enter a doorway and split at a fork. Reject mirroring, orbiting, shuffling at the arrival radius and constant path resets.

Watch one pull without orders. A defender can close a lane and brace into contact, a duelist cut across a flank and dash away, a caster plant at range and relocate under threat, and a marksman seek cover with a clear firing line. Make the role legible in both tactical decisions and [whole-body motion](animation-and-game-feel.md#reject-rigid-or-incomplete-performances). Break line of sight, remove the intended target and threaten the back line. Inspect responses, falls and recovery. Each fighter should have a reason to move and a reason to stay put.

Personality should be legible. An impatient duelist might announce an early pull and move ahead while the defender blocks a flank. A cautious archer may refuse an exposed order, explain why and offer a safe angle. Bound disobedience, telegraph it and allow counterplay. Random refusal with no feedback erodes agency.

### Direct one person under pressure

- Separate the selected companion, pinned enemy, intended spell recipient and pending order destination. A click selects by default. Empty ground clears ordinary selection unless the player is placing an order. In placement mode it commits a valid destination for the named recipients only. Keep pinned focus until explicitly cleared or invalid. Cancel and restore camera control on escape or focus loss.
- Put the selected actor's name, role, signature ability and direct commands within reach. Show whether the action affects one person, a subgroup or everyone. Make group scope deliberate. A quick ping and hold-and-drag wheel can supplement direct buttons and rebindable keys. Freeze camera look during radial selection and support a dead zone and cancel.
- Time-critical interrupts need a direct input. If a companion can watch for the next cast, distinguish that armed state from immediate use. Show the watched enemy, range, availability, eligibility, expiry and cancellation. Test a wrong target, an uninterruptible spell, the next eligible cast, death and a second press. One order must never spend twice.
- Verify the actor reaches the point, strikes the marked foe or actually stops the cast. Observe others continuing their duties. Report refusal, obstruction, completion or expiry. Connect a companion's tactical promise in dialogue to an available action or demonstrated autonomous behavior.

Give each companion a gradual trust meter with readable causes. Honor promises, rescues, preventable falls and choices. Count a fall once and allow recovery through later actions. Let trust change dialogue and initiative. Avoid a cascade where one defeat makes the party unusable.

## Read and control a healer's party

For a five-person PC party, pair self and selected target just below and to either side of the character, with the other four in a stable group below. Keep the dodge area and feet visible. Avoid extreme corners, touching trim and shared click regions. Use [crowded layout checks](interface-direction.md#check-crowded-layouts) with the longest names, multiple statuses, largest scale and actual casting overlays.

Show who is casting, the ability, interruptibility, cast progress and intended victim. Include target-of-target where focus matters. Anchor nameplates to actors, stagger crowded labels and use leader lines when displaced. Keep the actor visible. Distinguish hover, selection, queued recipient, enemy focus and assigned mark on both frame and actor. Every mark, role or forecast must have an explanation on hover and keyboard or controller focus.

Show simultaneous effects per actor with individual icons, duration or sweep, stacks, dispel priority, health, shields, range and downed state. Preserve urgent effects when space is tight. Hover or focus reveals the source, effect and time remaining. Never replace an existing buff with the latest debuff in a single shared text slot.

Preview the expected ordinary noncritical heal on its actual recipient, capped at missing health. Distinguish incoming damage, absorption and healing by shape, direction and text. Update a changing prediction and clear stale overlays on cancellation, death, retarget or resolution. Teach the first unfamiliar pattern in context. Keep the main bar stable with readable icons, cooldown sweeps and cast bars. Collapse irrelevant auxiliary hints while retaining availability information. Offer a compact optional contribution breakdown when useful.

Make mouseover healing discoverable during onboarding and configurable per binding. Allow a friendly spell on a hovered frame or eligible world ally without changing a persistent hostile target. State priority and fallback explicitly. Invalid, dead, out-of-range or blocked recipients should give feedback and avoid wasting resources or silently healing a different person. Lock the intended recipient when a cast queues and revalidate on release. Test changing hover and target mid-cast, rapid presses, edge overlap and hidden cursor during camera orbit.

For this healer style, offer eight [rebindable, swappable action slots](items-and-loadouts.md), a spellbook and skill guide. Explain cost, cast time, cooldown, legal targets and effect. Keep situational synergies such as a periodic heal treating bleeding or a shield countering fracture. Include buffs, cleansing, positioning and orders. Limited optional damage can fill a quiet moment. Keep support the main job and verify a support-only route.

## Give casting weight and mana a purpose

Use a shared timeline for target acquisition, windup, movement constraints, global recovery, release, effect, cost, sound, target reaction and interruption. Follow [combat timing](combat-design.md). Example starting points for a slower healer are a 1.5-second quick heal and a 2.5-second group heal, with a shared recovery window that overlaps rather than stacks accidentally with casting. Tune against enemy cues. Reserve instant effects for deliberate exceptions.

- A committed heal requires footing. Show the caster planting, drawing energy, releasing through the hands or staff and recovering. A movement or stun cancel interrupts visuals, sound and pending benefit together. Show cast progress and recipient. Queue at most the intended next action. Verify no early healing, duplicate cost, bonus cast or permanent lockout.
- Use sustained triage across several pulls. Compare an efficient sequence, indiscriminate spam, an emergency recovery and a support-focused route. Record starting and ending mana, time at cap, cost and gain by source, overheal, downtime, potions, failed casts and casualties. Measure before and after upgrades.
- If repeated casts finish at full mana, trace passive regeneration, refunds and encounter resets. If the only viable rotation requires repeatedly attacking for mana, provide a recovery decision that fits the support role. Tune resource costs, encounter length, rest windows and incoming pressure together. Efficient play should leave options while panic spending has consequences.
- Default to individual recovery after the area is safe for this style. Avoid instant party-wide combat revival. Telegraph the cost of a fall, trigger a measured trust consequence and verify an achievable recovery or retry route.
- Stage a rest with the party settling, handling food or drink, recovering over a readable interval and standing again. State who benefits and whether health, mana or both change. Test starting depleted, interrupting on both sides of consumption, completing and trying again at cap. Check actual resource deltas and inventory. Distinguish field supplies from a full night's rest. Choose timing that creates a decision without tedious repetition.

## Pace rewards across the adventure

Use [rewards, inventory and loadouts](items-and-loadouts.md) through the first and last boss. Make ordinary encounters yield world loot, supplies or modest progress. Keep gear useful across rooms. Save spell discoveries, new ranks and talent decisions for earned milestones. Compare two branches in a shared encounter. Reject runaway upgrades that erase mana, timing or tactics.

## Test from the information a player has

Give a fresh reviewer goals without revealing hotkeys, effect meanings or the solution. Run a connected route at normal speed. Pin a foe, select one companion, hover-heal a second and move only the first to ground. Predict an incoming hit and a heal, choose a counter to a simultaneous condition and stop a hostile cast. Verify everyone’s actual actions. Deliberately miss one warning, inspect the source, hit, fall and recovery, then survive it. Rest, win, claim and use the reward, revisit the hub and resume from a save. Ask which choice mattered and what changed. Keep footage and timing. Use telemetry afterward to diagnose errors. Resolve and replay failures before expanding.

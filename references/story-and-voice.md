# Story, dialogue and voice direction

Use for narrative games, quests, conversations and voiced scenes. Scale the work to the role of story. In a wordless game apply the cause, action and consequence checks to what players can see and do.

## Establish a reason to act

Before expanding the script, play out one complete thread on paper. Who wants what? What just went wrong? Why does the player care now? What can they do, what might it cost and what changes afterward? Connect the opening, turning points and payoff through those causes. Give a recurring image or sound a concrete meaning in play before relying on it for emotion. A warning whistle means the ferry is leaving. Hearing it from an empty dock can now raise a question.

At each scene separate facts the player needs for the next decision from mysteries they can pursue. Ground an unfamiliar term in a person, place, object or action. Show the cause before asking for a response. Make essential context available on every route, including after a skip or return from a save. Keep optional lore rewarding. Test objectives, signs, journals and spoken directions against the same current world state.

## Give a recurring character a life across scenes

For each central relationship sketch an ordinary activity, the pressure that changes its meaning and the next time the player sees it. What does this person want in the world? What do they believe about themselves that makes it hard? Who else depends on them? What would they do today, what could persuade them later and what would they still refuse? Give them a plan if the player stays away. Track the specific experience that changes their behavior. High trust alone cannot explain an unrelated confession or reversal.

Build the story around the game's strongest action. Draft two ways to force a difficult decision and choose the one the player can best understand and influence in play. Use the early game to establish the skill, the middle to challenge the assumption behind it and the climax to let the player use it under changed stakes. Move optional explanations to a quieter moment. A linear story can change what an action costs or means without offering a false choice.

**Example from a mountain rescue**

| Moment | What the player does and notices |
|---|---|
| Ordinary work | Learn to tension a safety line. Tess signs her apprentice's certificate, then quietly reties his knot. |
| Pressure | The apprentice rigs the only line across a ravine. The injured climber is getting colder. Testing the line buys safety at a cost everyone can see. A guard asks, “Didn't you sign him off?” Tess says, “I could see the knots then.” |
| Action | Load the stretcher now or spend heat and time on a test. Let the player work the same rope. Show who moves first, who takes the risk and what it costs. |
| Return | If the apprentice carried the load unaided, Tess starts to reach for his next knot, stops and hands him the crew's rope bag. If she had to redo the rig, he holds out the next knot for inspection. Let the player notice. |

**Rehearse this thread early.** After the visual benchmark, play from setup through the change and return with rough staging and temporary reads. Test what happens if the setup was optional or the player walks away. Try the crucial beat with the explanation removed. Restore enough context to make the situation legible while leaving room to interpret feelings. Fix the earliest missing cause, then finish the performance with [both actors and the prop](character-scenes.md#direct-both-sides-of-a-thought). Scale to the full journey once the scene works. This can be the same interaction used for the art and game feel checks.

## Edit the exchange before recording

Give each speaker an immediate want, a relationship to the listener, knowledge they can plausibly have and a way of handling stress. For each turn, identify what the speaker just noticed and what they want the listener to do, believe or feel. Write the reply to that specific moment. Protect competence, humor and restraint. Let acting carry an implication instead of explaining it twice.

**First draft**

> Pilot — The tide has taken its due.
>
> Mechanic — I have always feared the sea.

**Revision after the pilot spots a leak**

> Pilot — Water's coming through the hatch. Can you hold it?
>
> Mechanic — With both hands. You'll have to steer.

The mechanic braces. The player takes the wheel. A later glance at the rising water can bring back the urgency without repeating the exchange.

Draft the plain request, refusal, evasion or admission in private. Rewrite it as what this person can bring themselves to say to this listener. When resisted, let them change tactics. Give the person with most at stake room to answer. A quiet companion can act instead of taking a turn to comment. Keep a distinctive detail in quiet moments that has no job as a quest instruction.

Read adjacent lines aloud at play speed. Cut interchangeable quips, unexplained metaphors and abrupt emotional leaps. Hide speaker names and check whose priorities come through. Keep the [camera, eyelines and reaction beats](character-scenes.md) that already work. Revisit the words independently of how attractive the scene looks.

## Honor choices and promises

- If someone offers a tactic, verify the player can discover and use the command, or show the companion performing it under clear conditions. Rewrite the offer if the game cannot deliver it.
- Write response options that predict what the character will actually say or do. Show the listener's reaction. For visible trust or reputation, briefly identify who changed and in which direction, then update their record once. For hidden relationships, make the change legible through behavior.
- Follow through in a later line, decision, service or action. Recheck both branches, absent speakers, repeat visits and reloads. Stop obsolete requests and outdated combat calls.

### Test the same moment with different histories

Separate world facts, what each person witnessed or learned, and what was promised to whom. Keep a stable person ID across party roles. A replacement healer inherits the job, never the predecessor's memories. Before a greeting or bark plays, recheck the speaker, audience, event and current urgency. A specific discovery can supersede a routine greeting. Mark a revelation heard at the moment it lands. After an interruption retry only what still matters. Decide separately whether the underlying action already happened.

1. **Write the expected difference first**, using the player's interpretation of each available option. Name what must remain the same too. Agreeing to tell a family privately and making a public announcement can lead to the same town. They differ in who is approached first, what a bystander knows and what the journal promises.
2. From the same starting state change one decision or witness. Replay through the common scene, the return and a reload. Compare the spoken answer, action, journal, next objective, witness response and once-only effects. Include the most plausible refusal, absence, interruption or skipped setup. Preserve intended convergence and later changes of mind with a visible cause. For a linear story vary timing, knowledge or entry order where possible.
3. Assert these observations in project tests or use [check_story_routes.py](../scripts/check_story_routes.py) with independently written expectations and snapshots from real handlers. Read the actual displayed text too. A correct state flag can coexist with a misleading prompt. Confirm the test catches a swapped response or dropped callback in an isolated fixture. Track which commitments were exercised. A path count can conceal a fixed answer.

## Direct the voice as a scene

Choose a consistent scope such as complete voiced conversations, voiced combat calls with text conversations, or fully staged text. Use [audio guidance](ui-and-audio.md) and Sound by default for new speech within budget. For each recurring speaker record voice choice, pronunciation, pace, conversational distance and intention. Audition an ordinary exchange and a tense reply together with the other actor in the game mix. Start with a specific action such as reassuring a frightened friend. Reserve heightened delivery for earned changes in stakes.

Check every expected voiced line and branch against the final script and loaded clips. Listen through successive turns. Reject accidental gaps, stale takes, mismatched voices, exaggerated delivery, clipped endings and audio carried into the next line. Redirect or recast a weak performance, preserving strong takes. If optional speech remains unconvincing, use consistent staged text across the affected exchanges with expressive motion, ambience and precise sound effects. Disclose any unmet voice requirement.

For voiced scenes, keep a line ID, actor, expected clip or explicit text-only designation with the script. Check missing files, wrong speaker assignments and changes after edits at build time. During an unskipped pass log each expected start and finish against the live subtitle. Check every mismatch by ear with the normal mix. An audible room or music track can conceal a missing line from automated checks. Use a separate skip pass to test cancellation.

## First-play acceptance

1. Give a fresh reviewer the packaged opening and ordinary in-game onboarding. Withhold the synopsis and intended answers. After the first request, ask them to describe the problem, who cares, what they can do next and why. Have them act on that understanding.
2. Before commitment ask what they expect their action to do and why they chose it. On return ask what the other person wanted, what changed, what it cost and which earlier detail supports that reading. Listen for a moment they cared about or a point where they wanted to leave. Allow several defensible interpretations. Fix a missed practical consequence separately from a weak emotional payoff.
3. Give a fresh reviewer the route with the least context first, such as a missed optional scene and a replacement companion. Ask how the active person learned what happened. Prior knowledge from a complete run can hide missing setup. Separately replay from the same save with a different choice, a skipped exchange and subtitles with speech muted. Check objective continuity and restored controls. Listen to the voiced path at normal speed too.
4. Record the route, timestamps, actual interpretation, confusing line or missed cue and retest. Repair the earliest missing cause. Use a new reviewer when possible. Disclose self-review and untested branches. A successful dialogue trigger alone leaves comprehension unverified.

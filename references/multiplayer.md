# Multiplayer when the premise depends on other players

Identify whether players share one screen, a local network or an online session, and whether cooperation, competition or asynchronous turns drive the fun. Preserve the requested mode. A shared-screen design needs simultaneous input ownership and camera coverage. A networked brief requires real connected clients. Bots can supplement testing, training and empty seats.

State the intended player count and network reach in the brief. If unspecified, choose the simplest arrangement that supports the premise and disclose it early. Localhost, separate devices on a LAN and remote internet clients require different evidence. A request to play remotely requires a reachable transport. Use an authorized existing service or a self-hostable server when appropriate and identify any unverified remote step.

## Build the smallest real session first

1. Define who owns the world, each player's view, commands, scoring and save data. Prefer the existing engine network model or standard library transport. Use a local host or local server and a join code or address when appropriate. Keep secrets, privileged credentials and private services out of clients. Do not publish or provision external services without authorization.
2. Implement a full join path, ready state, synchronized start, gameplay, score or shared result, rematch and leave. For turn-based play include ownership, turn handoff and interrupted sessions. Give clear feedback for failed joins, full rooms and retries. Include matchmaking or voice when required by the brief, with a functional local test path and appropriate user controls.
3. Have the authority resolve contested actions such as collisions, damage, pickups and rewards. Validate commands against the rules and current round. Keep duplicate or late events from producing extra grants. Use input sequence numbers and snapshots where useful, reconcile predictions and smooth remote avatars without hiding corrections.
4. Define disconnection behavior. Offer rejoin with a current-state snapshot when appropriate. Otherwise transfer control, pause or return everyone cleanly to the lobby with a reason. Handle host departure, late join, stale sessions and fresh round resets explicitly.

## Prove it with separate players

Start with two independent clients using separate profiles in the same local session. Before release exercise the promised player count concurrently through a complete match and rematch. For a shared screen, connect distinct input assignments. Verify each can act and see the other's effects. Check simultaneous claims, divergent input, score agreement, round transition, rematch, departure and reconnect. Simulate practical latency and loss with the project's test facilities when possible. Record both perspectives for a contested moment. If full capacity was not exercised, state the maximum verified count and leave the larger claim unverified.

A browser tab in the background can be throttled. Use separate active clients or automation with observed update cadence. Keep internal authoritative state checks distinct from real input paths. Record build versions and client count. Local testing demonstrates local behavior. Label internet connectivity, external matchmaking, voice permissions, concurrency and load separately if untested.

# Design Notes

## Architecture

```mermaid
flowchart LR
  Player[Keyboard / Virtual Controller] --> Sim[Simulation Loop]
  Routes[data/routes.json] --> Sim
  Sim --> Canvas[Canvas Renderer]
  Sim --> Audio[WebAudio Horn and Bell]
  Sim --> Sync[BroadcastChannel Sync]
  Sync --> Phone[Mobile Controller Tab]
```

## Simulation model

- Throttle notches 0 to 8 add acceleration; brake percentage removes it; drag grows with speed; top speed is capped at 140 km/h.
- Each station leg is 1200 m in game scale. Stopping under 25 km/h at the station scores +100; arriving faster overshoots for −50.
- Signals turn yellow within 250 m of the next station.
- Scenery changes by route: fields, hills, mountains, desert, mixed.

## QR pairing note

The in-game QR panel renders a pairing-code graphic and shows the code. A scannable public QR needs a hosted URL: deploy with GitHub Pages, then encode `PAGES-URL/?controller=1` in any QR generator. Same-browser tabs sync live through BroadcastChannel; cross-device sync would need a small relay server and is not claimed here.

## Suggested GitHub metadata

- Description: Playable Pakistan railway train simulator with 8 routes, stations, platform shops, signals, keyboard and virtual mobile controller. HTML5 canvas game.
- Topics: train-simulator, pakistan-railways, railway-game, html5-game, canvas-game, javascript-game, simulator, train-game, karachi, green-line, web-game, mobile-controller

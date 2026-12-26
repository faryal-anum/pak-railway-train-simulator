# Pak Railway Train Simulator

A playable **true 3D Pakistan train simulator game** (Three.js / WebGL) in the browser: drive 8 railway routes across Pakistan from a track-level camera, stop at real named stations, pass platform shops and passengers, obey signals, and control throttle, brake, horn, bell, doors and lights with keyboard or a virtual mobile controller.

![Pak Railway Train Simulator board](assets/board.svg)

## Play

Open `index.html` in any browser. No build step; Three.js loads from a CDN, so an internet connection is needed for the 3D engine.

For a public link, enable GitHub Pages on this repository (Settings → Pages → deploy from `main`, root). Then encode the Pages URL in a QR code so a phone opens the controller view: `YOUR-PAGES-URL/?controller=1`.

## Routes

| Route | Train | Scenery |
|---|---|---|
| Karachi to Lahore | Karachi Express | Fields |
| Karachi to Peshawar | Khyber Mail | Mixed |
| Lahore to Faisalabad to Multan | Millat Express | Fields |
| Karachi to Quetta | Bolan Mail | Mountains |
| Rawalpindi to Peshawar | Awam Express | Hills |
| Lahore to Sialkot | Allama Iqbal Express | Fields |
| Multan to Rahim Yar Khan | Pakistan Express | Desert |
| Lahore to Rawalpindi | Green Line | Hills |

## Controls

| Key | Action |
|---|---|
| W / S | Throttle up / down |
| A / D | Brake / release brake |
| H | Horn |
| B | Bell |
| E | Doors open / close |
| L | Lights |
| R | Reverser |
| Space | Emergency brake |
| C | Camera: Front / Cab / Chase / Trackside |

On-screen virtual controller buttons work on touch screens. The QR Controller panel shows a pairing code; same-browser tabs sync through BroadcastChannel, and the controller view opens with `?controller=CODE`.

## Features

- 8 routes with station lists in [`data/routes.json`](data/routes.json)
- True 3D scene: gravel ballast, concrete sleepers, steel rails, passing loop, green locomotive with yellow chevrons and headlights, four coaches
- Pakistani town buildings and station shops with Urdu and English signs (chai, samosa, biryani, books, sweets, juice), passengers, rickshaw, poles and wires, trees, signals, route scenery (fields, hills, mountains, desert)
- Four cameras (Front track-level, Cab, Chase, Trackside) with the C key
- Day, sunset and night, plus clear, rain and fog weather
- Speed physics, station stopping score, overshoot penalty
- WebAudio horn, bell, track clack and engine hum
- Responsive layout for desktop and mobile

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Author

Faryal Anum — Software Engineer and Graphic Designer.

## License

MIT. See [LICENSE](LICENSE). This is an original fan-made simulator, not affiliated with Pakistan Railways.

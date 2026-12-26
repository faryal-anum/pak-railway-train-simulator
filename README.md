# Pak Railway Train Simulator

A playable **Pakistan train simulator game** in the browser: drive 8 railway routes across Pakistan, stop at real named stations, pass platform shops and passengers, obey signals, and control throttle, brake, horn, bell, doors and lights with keyboard or a virtual mobile controller.

![Pak Railway Train Simulator board](assets/board.svg)

## Play

Open `index.html` in any browser. No build step, no dependencies.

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

On-screen virtual controller buttons work on touch screens. The QR Controller panel shows a pairing code; same-browser tabs sync through BroadcastChannel, and the controller view opens with `?controller=CODE`.

## Features

- 8 routes with station lists in [`data/routes.json`](data/routes.json)
- Animated track, scenery by route, station buildings, chai, samosa, biryani, book, sweet and juice shops, passengers, signals
- Speed physics, station stopping score, overshoot penalty
- WebAudio horn and bell sounds
- Responsive layout for desktop and mobile

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Author

Faryal Anum — Software Engineer and Graphic Designer.

## License

MIT. See [LICENSE](LICENSE). This is an original fan-made simulator, not affiliated with Pakistan Railways.

# GL!TCH

[![Available on the FM-1 Firmware Hub](https://img.shields.io/badge/FM--1%20Firmware%20Hub-available-2ea44f)](https://thefirmwarehub.com/firmware/glitch/)

**A groovebox firmware for the M-VAVE FM-1 where the sequence glitches itself.** GL!TCH is
[GR!MM](https://github.com/GRiMMBIENT/grimm) 3.0 with **the glitch lane** at its heart. Any step of any track
can carry a glitch — STUT 16, STUT 32, REVERSE, TAPE STOP, CRUSH, CHOP, THROW, DROP — with a chance of its own, and when
the step plays the whole output stutters, reverses, crushes or drops out for the step's length, differently every bar.
Around it: a factory bank of its own (44 new sounds made for the lane), four scales of its own, and the GLITCH theme, a landscape that tears with the sound.

> **Version 3.2** (the glitch lane, a factory bank of its own, a landscape that follows the knobs; on GR!MM 3.0), tested
> on a real FM-1 ([3.2](docs/TEST-RESULTS-3.2.md), [3.1](docs/TEST-RESULTS-3.1.md), [3.0](docs/TEST-RESULTS-3.0.md),
> [3.0-beta](docs/TEST-RESULTS-3.0-beta.md): installed, left, installed back). Its package is on the
> [releases page](https://github.com/saulofilho/glitch/releases); the FM-1 Firmware Hub shows
> [2.0.2](https://thefirmwarehub.com/firmware/glitch/) until its page is updated. Unofficial firmware, not made or
> endorsed by M-VAVE: install at your own risk. Identity `FM-1_986`; the newer FM-1s' flash chip is supported.

**[Install it from the FM-1 Firmware Hub](https://thefirmwarehub.com/firmware/glitch/)** (in the browser, over USB) ·
**[The GL!TCH hub](https://saulofilho.github.io/glitch/)**: the sources, scales and sounds, and how to install ·
**[Boot it in your browser](https://saulofilho.github.io/glitch/emu/)** (the real firmware, no FM-1 needed) ·
**[The editor](https://saulofilho.github.io/glitch/emu/editor.html)** (sounds, samples, backup over USB)

**New here? → [First steps: your first song](docs/FIRST-STEPS.md)** (also [on the hub](https://saulofilho.github.io/glitch/guide.html)), then
the [manual](MANUAL.md) for every page and knob.

[![The GL!TCH hub: the glitched landscape, alive, and the name standing on its plain](docs/hub/landing.jpg)](https://saulofilho.github.io/glitch/)

Free and open source (GPL-3.0).

## On the unit

SEQ → GRID → **GLITCH**: the selected step's glitch and its chance; the grid marks steps that have one. Hold **SEQ +
G4** to SCATTER glitches over a pattern, **SEQ + A4** to clear them. HOME's landscape (THEME GLITCH, the one it starts
in) tears with the sound, and hard while a glitch sounds. Every screen below is shot from the firmware itself
(`tools/gen_screens.py`).

| GLITCH page | HOME, a glitch sounding | HOME | SEQ |
| :---: | :---: | :---: | :---: |
| ![The GLITCH page](docs/screens/glitch.png) | ![HOME torn by a glitch](docs/screens/home-glitch.png) | ![HOME](docs/screens/home.png) | ![The sequencer's grid](docs/screens/seq.png) |

## What is GR!MM's, what is GL!TCH's

GL!TCH changes a small part of GR!MM, and says so. Everything not in the right column is GR!MM 3.0's, by GRiMMBIENT
(and before it Dinghy, Felucca and SLOOP).

| | GR!MM 3.0 | GL!TCH 3.2 adds or changes |
| :--- | :--- | :--- |
| **Sequencer** | 4 tracks × 64 steps: NOTE, CHANCE, RATCHET, LENGTH, chords, step locks, swing, play modes, song mode, the tools (CLEAR … MUTATE), CLICK | **The glitch lane:** a glitch and its chance on any step (8 glitches, on the whole output for the step's length); the GLITCH page; SCATTER and UNGLITCH; saved with projects and slots, carried by COPY / PASTE |
| **Sound** | 7 sources (VA, FM, SAMPLE, VOICE, WHEEL, PHYS, PHASE), the effects (TAPE, GRAIN, DELAY, SPACE, MASTER, DRIVE), PERFORM's tricks, GENERATE | CRUSH and CHOP (new, for the lane); the others reuse PERFORM's tricks |
| **Screens** | Themes EYE, BRUTAL, MINIMAL | Theme **GLITCH** (the default): the landscape on HOME and at start-up, torn by the sound and by the lane; on HOME, CUTOFF darkens it, RES tears it, FX sets its sky's speed |
| **Factory bank** | 44 dark-ambient sounds | 44 new sounds, new settings and names, made for the lane: basses, plucks and hits that cut cleanly, pads, drones, digital textures (SUB PULSE, BYTE PLUCK, DATA FOG, MODEM TALK …); the choir TYPEs renamed ANDROID, GHOST, MEGACITY |
| **Scales** | 16 | IWATO, WHOLE TONE, INSEN, HIRAJOSHI in place of HUNGARIAN MINOR and DOUBLE HARMONIC |
| **Editor** | Sounds, samples, patterns, song, backup | Each step's glitch; slots' glitches (protocol objects 12–15) in IMPORT, SEND, PREVIEW and BACKUP |

## Try it in the browser

The emulator is `firmware/src/grimm.c` itself — the code the FM-1 runs — compiled to WebAssembly and played on a fake
FM-1 (`firmware/src/fm1_web.c`). No hardware needed.

```bash
python3 -m http.server 8080
```

- **`http://localhost:8080/hub/`** — the hub: the sources (with a teaser each), the unit's screens, the scales, the sounds and the install.
- **`http://localhost:8080/hub/guide.html`** — first steps: your first song.
- **`http://localhost:8080/hub/manual.html`** — the manual, as a page.
- **`http://localhost:8080/hub/emu/`** — the FM-1 panel. Computer keyboard or Web MIDI.
- **`http://localhost:8080/hub/emu/editor.html`** — the editor: sounds, samples, and a backup of the unit (Chrome or Edge).

![The emulator: the FM-1's panel, HOME on its screen](docs/hub/emulator.jpg)

To rebuild everything that is made from the firmware (the WebAssembly, the host tests, the screens, the hub) on any
computer with Docker:

```bash
tools/docker_refresh.sh 3.2
```

Or by hand, with Emscripten: `web/build_web.sh` (-> `web/dist/`), then `python3 tools/gen_hub.py`.

## Install on the FM-1

On the unit the boot screen reads **GL!TCH**; colour 1 is pink (SYSTEM has lemon, teal and violet).

The easy way: open [GL!TCH on the FM-1 Firmware Hub](https://thefirmwarehub.com/firmware/glitch/) in Chrome or Edge, connect the
FM-1 over USB and install from the page. From the source:

```bash
tools/get_toolchain.sh                             # the JieLi toolchain (once; the AC79 SDK too: docs/BUILDING.md)
./build.sh --release 3.2                             # -> build/glitch-3.2.fwsc
python3 tools/fm1_install.py build/glitch-3.2.fwsc   # flash a connected FM-1 over USB
```

## Tested on the unit

Each release is installed on a real FM-1 over USB, from another firmware, left again and installed back, each step
confirmed by the identity the unit answers (`python3 tools/fm1_install.py --info`; it needs `mido` and
`python-rtmidi`): 3.0-beta on 2026-12-01 ([results](docs/TEST-RESULTS-3.0-beta.md)), 2.0 on 2026-11-15
([results](docs/TEST-RESULTS-2.0.md)). Each file also lists what was not tested.

## The hub

| The sources, a teaser each | The unit's screens | The manual |
| :---: | :---: | :---: |
| ![The seven sources](docs/hub/sources.jpg) | ![The screens, as the firmware draws them](docs/hub/unit.jpg) | ![The manual, as a page](docs/hub/manual.jpg) |

`tools/gen_hub.py` makes the hub's data from the firmware source and copies the web build into it:

```bash
python3 tools/gen_hub.py --version 3.2
```

- `hub/glitch-data.js` — the scales (`firmware/src/scale.c`), the factory sounds (`store.c`) and the sources.
- `hub/emu/` — the WebAssembly emulator and the editor (from `web/dist`).
- `hub/screens/`, `hub/manual.html`, `hub/guide.html` — the manual, the first-steps guide (`docs/FIRST-STEPS.md`) and their screens; `hub/og.png` — the social card (`tools/gen_screens.py` makes it from the boot screen and HOME).

If a host build exists (`tests/run_host.sh`, Linux), `gen_hub.py` also renders the hub's audio to `hub/audio/`: a
short demo (`demo.mp3`, the **Hear it** button) and a teaser a source (`src-xx.mp3`, the play button on each source's
card) — WAV when no encoder is around, MP3 when `ffmpeg` is on the PATH. Pass `--no-audio` to keep what is there.

`.github/workflows/pages.yml` publishes `hub/` to GitHub Pages; `release.yml` builds and attests
`build/glitch-X.Y.fwsc` when you push a `v*` tag.

## Presentation

A short deck about the project, in English: [docs/GLITCH-deck.pdf](docs/GLITCH-deck.pdf) (its source: `docs/deck/`).

## Project structure

```
glitch/
├── firmware/            # the GPL-3.0 engine (firmware/src/: GR!MM's, with the glitch lane: seq.c, perform.c)
├── hub/                 # the GitHub Pages site: index.html, manual.html, glitch.css, land.js (the landscape),
│                        #   glitch-data.js, audio/, screens/, emu/ (the emulator and the editor)
├── web/                 # the browser build: panel.js, worklet.js, editor, build_web.sh -> web/dist
├── tools/               # build.py, fm1_install.py, gen_hub.py, gen_screens.py, docker_refresh.sh …
├── tests/               # host-mode tests (tests/run_host.sh)
├── docs/                # first steps, API, building, protocols, test results; screens/ (the manual's), hub/ (this page's pictures)
├── build.sh             # build the .fwsc package (JieLi toolchain)
├── MANUAL.md            # the full manual (docs/FIRST-STEPS.md: the short way in)
└── README.md
```

## Credits

- Based on **GR!MM** by [GRiMMBIENT](https://github.com/GRiMMBIENT/grimm), and through it on
  [Dinghy](https://github.com/zvenson/dinghy), [Felucca](https://github.com/hugelton/Felucca) and
  [SLOOP](https://github.com/isod89/sloop-fm1).
- GR!MM's engines, sequencer, effects, themes and editor are its authors' work; GL!TCH's own part is listed in
  [What is GR!MM's, what is GL!TCH's](#what-is-grmms-what-is-glitchs).
- The look (the hub's and the FM-1's screen) is a glitched landscape: posterised bands of mint, teal and lemon torn
  to pink and violet, drawn by the same code on the unit (`firmware/src/ui.c`) and on the page (`hub/land.js`).
- GPL-3.0. Third-party licences in [LICENSING.md](LICENSING.md). M-VAVE and FM-1 are trademarks of their owners;
  GL!TCH is not affiliated with or endorsed by them.

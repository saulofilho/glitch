# Changelog

All notable changes to GL!TCH are noted here. The firmware engine follows GR!MM; this file tracks GL!TCH's own
identity (sounds, scales, hub) and releases.

## [3.2] — 2026-12-03

Tested on a real FM-1 ([docs/TEST-RESULTS-3.2.md](docs/TEST-RESULTS-3.2.md)).

- **HOME's landscape follows the knobs** (THEME GLITCH), by the selected track: CUTOFF its light (closed: dark), RES
  tears its rows even in silence, FX the sky's speed (0 still, 200 % twice as fast). Left at their defaults, the
  landscape is as before. `tests/glitch_page_test.py` checks each by frames.

## [3.1] — 2026-12-03

Tested on a real FM-1 ([docs/TEST-RESULTS-3.1.md](docs/TEST-RESULTS-3.1.md): installed over 3.0, every factory sound
heard).

- **A factory bank of its own.** The 44 factory sounds are new: new settings and new names, no longer GR!MM's bank
  renamed. Made for the glitch lane: six basses (SUB PULSE, ZAP BASS, WOBBLE UNIT …), plucks and leads that a stutter or
  a chop cuts cleanly (BYTE PLUCK, SQUARE STAB, CHIP LEAD …), pads and drones to tear, digital textures (MODEM TALK,
  DEAD PIXELS …), three choirs (VOCODER LINE, CHOIR.EXE, LOW ORACLE) and two hits (DATA TOM, TICK). Each one checked on
  the host: it loads by name, sounds, never clips; the level, meter and FX-bus tests pass on all 44.
- Projects and slots that hold a factory sound keep its settings (a track stores the sound itself, not its number).
- Tests that picked a sound by its place in PRESETS now pick the new bank's equivalent; `tests/data/tapeoff.sha256`
  remade for the new sounds (the test's point, TAPE off to the bit as the reference, is unchanged).

## [3.0] — 2026-12-03

Tested on a real FM-1 ([docs/TEST-RESULTS-3.0.md](docs/TEST-RESULTS-3.0.md); 3.0-beta: installed, left, installed back).


- **On GR!MM 3.0** (was 2.0.2): its themes, the LEVELS page, DRIVE as a send, CLICK, a scale per track (MODE SOLO),
  GENERATE saved with the project, song mode that keeps tracks running.
- **THEME GLITCH**, the fourth theme and the one GL!TCH opens on: the glitched landscape on HOME and at boot, GL!TCH's
  palette. GR!MM's EYE, BRUTAL and MINIMAL stay, one turn of SYSTEM 3's THEME away.
- The scales only renamed in 2.0 are back to their names: NATURAL MINOR, DORIAN, MINOR PENTATONIC.
- **The glitch lane**: every step can carry a glitch — STUT 16, STUT 32, REVERSE, TAPE STOP, CRUSH, CHOP, THROW, DROP —
  with a chance of its own; it sounds on the whole output for the step's length. Saved with the project (save version 9)
  and the slots; COPY / PASTE carry it; older projects load with none.
- **On the unit:** SEQ → GRID → **GLITCH** → PATTERN SETTINGS: KNOB 1 the selected step's GLITCH, KNOB 2 its CHANCE; the
  grid marks a step with a glitch with a pink corner. **Hold SEQ + G4: SCATTER** (3–5 steps get a random glitch),
  **SEQ + A4: UNGLITCH** (the pattern's glitches gone); both undoable (EDIT + OCT-). HOME's landscape tears hard while
  a glitch fires.
- **The editor** sets a step's GLITCH and GLITCH CHANCE, marks it G in the grid, reads and sends a slot's glitches with
  its patterns (new objects 12–15), keeps them in pattern files (`"gl"`, ignored by GR!MM's editor) and in BACKUP.
- **The words, honest about GR!MM:** the manual is GR!MM 3.0's with GL!TCH's part marked; the README, hub,
  `fmhub.json` and deck say GL!TCH is GR!MM 3.0 plus the glitch lane, and that the factory sounds are GR!MM's under
  new names. The hub's *Hear it* is a pattern glitching itself; the first-steps guide has a glitch step.

## Unreleased

- **On the FM-1 Firmware Hub**: https://thefirmwarehub.com/firmware/glitch/ (2.0.2, published 2026-11-15).
- **A presentation deck** (`docs/GLITCH-deck.pdf`, made from `docs/deck/`).
- **First steps** (`docs/FIRST-STEPS.md`, on the hub as `guide.html`): from switching it on to a first song (a scale,
  a pad in chords, a RANDOM lead, a GENERATE choir, the mix, a slot), then playing it live.

## [2.0.2] — 2026-11-15

For the FM-1 Firmware Hub's check of 2.0.

(A `v2.0.1` tag exists, set one commit too early: its package is 2.0's code under another number, still answering
`FM-1_966`. 2.0.2 is the first release with these changes.)

- **Its own identity: `FM-1_986`.** 2.0 answered `FM-1_966`, GR!MM's, so an installer could not tell the two apart.
  `tools/fm1_sample_upload.py` talks to either.
- **Newer FM-1s** (UC25HQ80 flash, `0xB36014`, units sold since autumn 2026) are accepted beside the Puya chip, in the
  app, the rescue and the update loader: on them 2.0 kept its saves in RAM only and its loader refused to write.
- **`fmhub.json` says where the sounds come from** (the four factory samples: GR!MM's, CC0; the hub's recordings: made
  from this firmware).

## [2.0] — 2026-11-15

### Hub and web
- **A new look, off a glitched landscape**: night navy, mint ink, pink for what is lit, the sky's teal and lemon. The
  hub is an editorial page (the landscape itself, alive, at its top: `hub/land.js`, the firmware's own drawing), the
  emulator's panel and the editor follow. It replaces the amber phosphor-CRT look and its colour cycle.
- **The manual is a page**: `hub/manual.html` draws `MANUAL.md` with its screens (the hub's link to the bare `.md` did
  not open on GitHub Pages).
- **New hub (`hub/`)**, published to GitHub Pages: the seven sources, the sixteen scales (each as twelve cells), the
  forty-four factory sounds by category and the install steps, all generated from the firmware source.
- **Social card** `hub/og.png` (1200×630): the boot screen and HOME, side by side (`tools/gen_screens.py`).
- **`tools/gen_hub.py`**: makes `hub/glitch-data.js` from `firmware/src/scale.c` and `store.c`, copies the web build
  (`web/dist`) into `hub/emu/`, and (when the host build exists) renders a short audio teaser
  `hub/audio/demo.{mp3,wav}` — WAV with no toolchain, MP3 when ffmpeg is present — surfaced on the landing as the
  **Hear it** button.
- **`tools/gen_screens.py`**: the manual's 19 screens and `docs/card.png`, shot from the firmware in host mode (they
  were GR!MM's before). **`tools/docker_refresh.sh`** runs the browser build, the host tests, the screens and the hub
  in Docker, on any computer.
- **Tests** follow GL!TCH's bank and accent (PHASE LINE 2's DCW against GLITCH LEAD; the CUT / DRY warning in the accent).
- **A teaser a source** on the hub: a play button on each of the seven sources' cards (`hub/audio/src-xx.mp3`, made by
  `tools/gen_hub.py` from the host build).
- **GitHub Actions**: `pages.yml` publishes `hub/`; `release.yml` builds and attests `build/glitch-X.Y.fwsc` on a tag.
- **Removed** the parallel hand-written JavaScript synth (`index.html`, `play.html`, `css/`, `js/`): the web presence
  is now the hub plus the WebAssembly emulator, as in the COQUI reference project.

### Firmware (GL!TCH identity on GR!MM 2.0)
- **The screen redrawn**: a new palette (night navy, sea, mint, pale; accents PINK, LEMON, TEAL, VIOLET), and HOME and
  the boot screen as a glitched landscape whose bands drift and whose rows tear with the sound (in place of the
  matrix rain).
- **Fixed:** MIXER 1 crashed the unit: the matrix rain's column count was a macro named `MX_N`, shadowing the
  mixer's six tiles (a null label drawn, SELECT ran past DRIVE). Found by the host tests once they ran on Linux.
- 44 factory sounds across 9 categories (DRONE, PAD, BELL, ORGAN, KEYS, BASS, TEXTURE, VOICE, OTHER).
- 16 scales including Cyber Dorian, Phrygian Dominant, Iwato, Whole Tone, Noir Pentatonic, Insen, Hirajoshi.
- Seven sources: Cyber-Analog (VA), Neon-FM, Cyber Lo-Fi sampler, Android Choir (formant), Grid Wheel, Metallic
  Resonator (PHYS), Phase.
- Boot screen reads GL!TCH; colour 1 is pink on the unit.

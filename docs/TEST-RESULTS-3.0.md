# GL!TCH 3.0 on a real FM-1

Tested on 2026-12-03, over USB, with `tools/fm1_install.py`. Each step is confirmed by the identity the unit answers
(`fm1_install.py --info`).

The package: `build/glitch-3.0.fwsc`, built from `main` at `3ff718e` (`./build.sh --release 3.0`),
SHA-256 `59c5b9612da102f0b9d4db2dd5c24208cd633448db30fb7b8d3277976c30c8f1`, identity `FM-1_986`
(image 574,020 of 581,564 B of flash; RAM `.data + .bss` 90,552 of 98,304 B).

| # | Step | Package | The unit answered |
| :-- | :--- | :--- | :--- |
| 0 | Before: another firmware (BAILE, the author's) | — | `FM-1_808130` |
| 1 | Install GL!TCH 3.0 from it | `glitch-3.0.fwsc` | `FM-1_986` |

On the unit, checked by eye and ear after step 1: SEQ opens GRID, then GLITCH; KNOB 1 sets the step's glitch and its
pink corner shows in the grid; it is heard on its step while playing; SEQ + G4 (SCATTER) and SEQ + A4 (UNGLITCH) work;
HOME's landscape tears hard while a glitch sounds.

## What this does not cover
- **Leaving and coming back** with 3.0 itself: not done this time (by choice, to keep the unit's state simple).
  3.0-beta, the same install path and loader, was installed, left to COQUÍ and installed back on 2026-12-01
  ([TEST-RESULTS-3.0-beta.md](TEST-RESULTS-3.0-beta.md)).
- **The lane's CPU load** on the heaviest scene (four tracks, chords, effects, a glitch firing): not measured.
- **The official firmware, the newer flash chip (UC25HQ80), an interrupted update.**

Before the hardware: 835 host checks pass (`tests/run_host.sh`, on Linux in Docker); `web/test_web.mjs` passes against
the browser build.

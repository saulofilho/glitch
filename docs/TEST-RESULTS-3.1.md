# GL!TCH 3.1 on a real FM-1

Tested on 2026-12-03, over USB, with `tools/fm1_install.py`. Each step is confirmed by the identity the unit answers
(`fm1_install.py --info`).

The package: `build/glitch-3.1.fwsc`, built from `main` at `7953de0` (`./build.sh --release 3.1`),
SHA-256 `6411098a32720c230ee4dcdad1c0b7d710ef8c16abb08cc017d3e18db2a6e566`, identity `FM-1_986`
(image 574,020 of 581,564 B of flash; RAM `.data + .bss` 90,552 of 98,304 B).

| # | Step | Package | The unit answered |
| :-- | :--- | :--- | :--- |
| 0 | Before: GL!TCH 3.0 | — | `FM-1_986` |
| 1 | Install GL!TCH 3.1 over it | `glitch-3.1.fwsc` | `FM-1_986` |

On the unit, by ear after step 1: the 44 new factory sounds, stepped through with PRESETS, as notes and chords; all
good.

## What this does not cover
- **Leaving and coming back** with 3.1 itself: not done (3.1 changes only the factory bank; 3.0-beta, the same install
  path and loader, was installed, left and installed back on 2026-12-01,
  [TEST-RESULTS-3.0-beta.md](TEST-RESULTS-3.0-beta.md)).
- **The official firmware, the newer flash chip (UC25HQ80), an interrupted update.**

Before the hardware: 835 host checks pass (`tests/run_host.sh`, on Linux in Docker); `web/test_web.mjs` passes (130)
against the browser build. On the host, each factory sound loads by its name, sounds and never clips.

# GL!TCH 3.2 on a real FM-1

Tested on 2026-12-03, over USB, with `tools/fm1_install.py`. Each step is confirmed by the identity the unit answers
(`fm1_install.py --info`).

The package: `build/glitch-3.2.fwsc`, built from `main` at `e4de5b4` (`./build.sh --release 3.2`),
SHA-256 `2eb9183c11547e1e79b47a4e13054e128e00bafaa54c6cf8e6679742bdfd6fa0`, identity `FM-1_986`
(image 574,296 of 581,564 B of flash; RAM `.data + .bss` 90,568 of 98,304 B).

| # | Step | Package | The unit answered |
| :-- | :--- | :--- | :--- |
| 0 | Before: GL!TCH 3.1, then a 3.2-dev package (the same code, another version number) | `glitch-3.2-dev.fwsc` | `FM-1_986` |
| 1 | Install GL!TCH 3.2 over it | `glitch-3.2.fwsc` | `FM-1_986` |

On the unit, by eye, on the 3.2-dev package (the same code as 3.2): HOME's landscape follows the selected track's
knobs — CUTOFF darkens it, RES tears it, FX sets the sky's speed; all good. After step 1, only the install and the
identity were checked.

## What this does not cover
- **The CPU cost** of the landscape's knob-driven redraws: not measured on the unit.
- **Leaving and coming back** with 3.2 itself: not done (the same install path and loader as 3.0-beta, installed, left
  and installed back on 2026-12-01, [TEST-RESULTS-3.0-beta.md](TEST-RESULTS-3.0-beta.md)).
- **The official firmware, the newer flash chip (UC25HQ80), an interrupted update.**

Before the hardware: 841 host checks pass (`tests/run_host.sh`, on Linux in Docker); `web/test_web.mjs` passed against
the browser build of the same code (3.2-dev).

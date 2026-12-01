# GL!TCH 3.0-beta on a real FM-1

Tested on 2026-12-01, over USB, with `tools/fm1_install.py`. Each step is confirmed by the identity the unit answers
(`fm1_install.py --info`).

The package: `build/glitch-3.0-beta.fwsc`, built from `main` at `673ab45` (`./build.sh --release 3.0-beta`),
SHA-256 `079d2b2e97e3953ec58f57938343f95fe3d98f36cb46f7df479be73e146b815f`, identity `FM-1_986`.

| # | Step | Package | The unit answered |
| :-- | :--- | :--- | :--- |
| 0 | Before: the official firmware | — | `FM-1_015` (M-VAVE V15) |
| 1 | Install GL!TCH 3.0-beta from the official firmware | `glitch-3.0-beta.fwsc` | `FM-1_986` |
| 2 | Leave GL!TCH: install COQUÍ 1.1.1 over it | `coqui-1.1.1.fwsc` from its GitHub release | `FM-1_923` |
| 3 | Come back: install GL!TCH 3.0-beta over COQUÍ | `glitch-3.0-beta.fwsc` | `FM-1_986` |

On the unit, checked by eye and ear after step 3: it opens on THEME GLITCH (the landscape at boot and on HOME), the
mixer pages (MIXER 1, LEVELS) open, and the factory sounds play.

## What this does not cover
- **Back to the official firmware.** Leaving was tested to COQUÍ; no V15 package was at hand.
- **The newer flash chip** (UC25HQ80): this unit's chip was not read; the support is GR!MM 3.0's.
- **An interrupted update**, the USB rescue, and the CPU load of the heaviest scene.

Before the hardware: 804 host checks pass (`tests/run_host.sh`, on Linux in Docker), and the browser build boots on
THEME GLITCH.

#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 GL!TCH
"""GL!TCH's theme, GLITCH (SYSTEM 3's THEME, the fourth: GR!MM's EYE, BRUTAL and MINIMAL keep their numbers), in host
mode (tests/run_host.sh):
  - HOME is the glitched landscape (its mint sky, its pink and violet torn corner, its navy hills), the four levels on its
    plain, the palette's night navy behind; it moves (the bands drift) and tears harder while something plays
  - the boot screen is the landscape with the name across it
  - THEME GLITCH the first time: settings this firmware has not seen (none, GR!MM's, GL!TCH 2.x's) open on GLITCH and are
    marked (bit 7 of the last byte); a THEME chosen after that is kept (EYE stays EYE)
  - EYE's own pixels are GR!MM's: tests/theme_test.py
  python3 tests/glitch_theme_test.py [build/host/grimm]"""
import os
import re
import subprocess
import sys
from pathlib import Path

EXE = sys.argv[1] if len(sys.argv) > 1 else "build/host/grimm"
OUT = Path("build/host/glitch")
OUT.mkdir(parents=True, exist_ok=True)
GL = {"GRIMM_THEME": "3"}
bad = 0

NIGHT, MINT, MAG, PUR, NAVY = (8, 16, 32), (136, 228, 136), (200, 24, 160), (88, 28, 152), (32, 72, 120)


def check(what, ok, detail=""):
    global bad
    print(f"  {'ok' if ok else 'FAIL':4s}  glitch theme: {what}" + (f" ({detail})" if detail and not ok else ""))
    bad += not ok


def film(name, ev, end, env=None, fps=4):
    for f in OUT.glob(f"{name}-*.ppm"):
        f.unlink()
    path = OUT / f"{name}.txt"
    path.write_text("".join(f"{t} {s}\n" for t, s in sorted(ev, key=lambda e: e[0])) + f"{end} end\n")
    r = subprocess.run([EXE, str(OUT / name), str(path), str(fps)], capture_output=True, text=True, check=True,
                       env=dict(os.environ, **(env or {})))
    return (lambda ms: (OUT / f"{name}-{ms * fps // 1000 + 1:05d}.ppm").read_bytes()), r.stdout


def near(c, k, tol=14):
    return all(abs(a - b) <= tol for a, b in zip(c, k))


def count(ppm, col, box=(0, 0, 240, 240)):
    m = re.match(rb"P6\s+(\d+)\s+(\d+)\s+\d+\s", ppm)
    w, d = int(m.group(1)), ppm[m.end():]
    x0, y0, x1, y1 = box
    return sum(1 for y in range(y0, y1) for x in range(x0, x1) if near(tuple(d[3 * (y * w + x):3 * (y * w + x) + 3]), col))


PIC = (12, 40, 228, 160)                        # HOME's picture: 54 x 30 cells of 4 px from (12, 40)

# ---- HOME: the landscape, quiet and playing
f, _ = film("home", [(8000, "keys 0x891"), (10500, "keys 0")], 11000, GL)
quiet, quiet2, loud = f(6250), f(7250), f(9500)
sky, corner, hills = count(quiet, MINT, PIC), count(quiet, MAG, PIC) + count(quiet, PUR, PIC), count(quiet, NAVY, PIC)
check("HOME is the landscape: its mint sky, its pink and violet corner, its navy hills fill the picture",
      sky > 3000 and corner > 300 and hills > 1500, f"mint {sky}, pink/violet {corner}, navy {hills}")
check("the palette's night navy is the background (the header's row)", count(quiet, NIGHT, (0, 24, 240, 40)) > 1500,
      count(quiet, NIGHT, (0, 24, 240, 40)))
check("the landscape moves on its own: two quiet frames a second apart differ", quiet != quiet2)
check("while a chord plays, a track's level stands on the plain (the accent, pink, under the picture's bottom)",
      count(loud, (230, 42, 168), (40, 120, 228, 160)) > count(quiet, (230, 42, 168), (40, 120, 228, 160)) + 40,
      f"{count(quiet, (230, 42, 168), (40, 120, 228, 160))} -> {count(loud, (230, 42, 168), (40, 120, 228, 160))}")

# ---- the boot screen
b, _ = film("boot", [], 6000, GL)
boot = b(3000)
check("the boot screen is the landscape across the whole screen (mint and navy everywhere, the name's band dark)",
      count(boot, MINT) > 8000 and count(boot, NAVY) > 3000, f"mint {count(boot, MINT)}, navy {count(boot, NAVY)}")

# ---- THEME GLITCH the first time, the THEME chosen after that kept
FIRST, CHOSEN = OUT / "set_first.bin", OUT / "set_eye.bin"
for p in (FIRST, CHOSEN):
    p.unlink(missing_ok=True)
SYS3 = [(6100, "down 8"), (6900, "up 8"), (7000, "btn 8"), (7100, "btn 8")]    # HOME held: SYSTEM; then SYSTEM 2, SYSTEM 3
_, o = film("first", SYS3 + [(7300, "enc 2 1"), (7400, "enc 2 -1"), (7600, "probe")], 11000,
            {"GRIMM_GL_FIRST": "1", "GRIMM_SETTINGS_OUT": str(FIRST)})
s = FIRST.read_bytes()
check("no settings yet: the FM-1 opens on THEME GLITCH, and saves it marked as seen (the last byte: theme 3, bit 7)",
      len(s) == 170 and s[-1] & 0x30 == 0x30 and s[-1] & 0x80, s[-3:].hex())
_, o = film("pickeye", SYS3 + [(7300, "enc 4 -3")], 11000,
            {"GRIMM_GL_FIRST": "1", "GRIMM_SETTINGS_IN": str(FIRST), "GRIMM_SETTINGS_OUT": str(CHOSEN)})
c = CHOSEN.read_bytes()
check("THEME turned to EYE is saved as EYE (theme 0), still marked", c[-1] & 0x30 == 0 and c[-1] & 0x80, c[-3:].hex())
e, _ = film("keepeye", [], 7000, {"GRIMM_GL_FIRST": "1", "GRIMM_SETTINGS_IN": str(CHOSEN)})
check("and EYE stays EYE at the next power-on (no landscape on HOME)", count(e(6500), MAG, PIC) + count(e(6500), PUR, PIC) < 50,
      count(e(6500), MAG, PIC) + count(e(6500), PUR, PIC))
old = OUT / "set_old.bin"
old.write_bytes(c[:-1] + bytes([c[-1] & 0x7F]))   # (settings from before: no mark, THEME EYE)
o2, _ = film("oldset", [], 7000, {"GRIMM_GL_FIRST": "1", "GRIMM_SETTINGS_IN": str(old)})
check("settings saved before (GR!MM's, GL!TCH 2.x's: no mark, THEME EYE) open on GLITCH once",
      count(o2(6500), MAG, PIC) + count(o2(6500), PUR, PIC) > 300, count(o2(6500), MAG, PIC) + count(o2(6500), PUR, PIC))

print("glitch theme test: " + ("passed" if not bad else "FAILED"))
sys.exit(1 if bad else 0)

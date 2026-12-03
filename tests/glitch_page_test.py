#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 GL!TCH
"""GL!TCH 3.0's glitch lane on the unit, in host mode (tests/run_host.sh): the GLITCH page, SCATTER, UNGLITCH, the
landscape's tear.
  - SEQ's round: GRID, GLITCH, PATTERN SETTINGS
  - on GLITCH, KNOB 1 the selected step's glitch, KNOB 2 its chance: the step fires as set; EDIT + OCT- undoes it
  - SEQ held + G4 SCATTER puts glitches on the pattern (they fire); SEQ held + A4 UNGLITCH takes them all off; undo
    brings them back
  - HOME (THEME GLITCH), a silent pattern: the landscape the same frame for frame with no glitch; torn while one fires,
    whole again after STOP
  python3 tests/glitch_page_test.py [build/host/grimm]"""
import os
import subprocess
import sys
from pathlib import Path

EXE = sys.argv[1] if len(sys.argv) > 1 else "build/host/grimm"
OUT = Path("build/host/glitch_page")
OUT.mkdir(parents=True, exist_ok=True)
STEP = 125                                      # a 1/16 at 120 BPM
BAR = 16 * STEP
PG_GRID, PG_PATTERN, PG_GLITCH = 15, 16, 32
bad = 0


def check(what, ok, detail=""):
    global bad
    print(f"  {'ok' if ok else 'FAIL':4s}  glitch page: {what}" + (f" ({detail})" if detail and not ok else ""))
    bad += not ok


def run(name, ev, end, env=None, fps=None):
    path = OUT / f"{name}.txt"
    path.write_text("".join(f"{t} {e}\n" for t, e in sorted(ev, key=lambda x: x[0])) + f"{end} end\n")
    r = subprocess.run([EXE, str(OUT / name), str(path)] + ([str(fps)] if fps else []), capture_output=True, text=True,
                       check=True, env=dict(os.environ, **(env or {})))
    return [l for l in r.stdout.splitlines() if l.startswith("probe")]


def pages(pr):
    return [int(p.split(" ui page ")[1].split()[0]) for p in pr]


def fires(pr):
    return [int(p.split(" glitch ")[1].split()[1]) for p in pr]


def tool(t, key):                               # SEQ held + a key (its bit), let go
    return [(t, "down 11"), (t + 50, f"keys {key:#x}"), (t + 150, "keys 0"), (t + 200, "up 11")]


UNDO = lambda t: [(t, "down 6"), (t + 50, "btn 0"), (t + 150, "up 6")]   # EDIT held + OCT-
G4, A4 = 1 << 14, 1 << 16

# ---- SEQ's round
pr = run("round", [(6000, "btn 11"), (6100, "probe"), (6300, "btn 11"), (6400, "probe"), (6600, "btn 11"), (6700, "probe")], 7000)
check("SEQ's round: GRID, GLITCH, PATTERN SETTINGS", pages(pr) == [PG_GRID, PG_GLITCH, PG_PATTERN], pages(pr))

# ---- the page's knobs set the selected step (step 1): DROP, chance 100 %
SET = [(6000, "btn 11"), (6200, "btn 11"), (6400, "enc 2 20"), (6600, "enc 3 20")]
PLAY = 7000
pr = run("knobs", SET + [(PLAY, "btn 12"), (PLAY + 2 * BAR - 20, "probe")], PLAY + 2 * BAR)
check("on GLITCH, KNOB 1 and KNOB 2 set step 1's glitch and chance: it fires every bar (two bars: 2)", fires(pr) == [2], fires(pr))
pr = run("knobundo", SET + UNDO(6800) + [(PLAY, "btn 12"), (PLAY + 2 * BAR - 20, "probe")], PLAY + 2 * BAR)
check("EDIT + OCT- undoes the step's glitch: none fires", fires(pr) == [0], fires(pr))
pr = run("knobhalf", [(6000, "btn 11"), (6200, "btn 11"), (6400, "enc 2 20"), (PLAY, "btn 12"),
                      (PLAY + 16 * BAR - 20, "probe")], PLAY + 16 * BAR)
check("KNOB 2 left at its lowest (1 in 16): step 1 fires seldom (16 bars: 0 .. 6)", 0 <= fires(pr)[0] <= 6, fires(pr))

# ---- SCATTER, UNGLITCH, undo
pr = run("scatter", [(6000, "btn 11")] + tool(6200, G4) + [(PLAY, "btn 12"), (PLAY + 4 * BAR - 20, "probe")], PLAY + 4 * BAR)
check("SEQ held + G4 (SCATTER): the pattern's glitches fire (four bars: some)", fires(pr)[0] >= 1, fires(pr))
pr = run("unglitch", [(6000, "btn 11")] + tool(6200, G4) + tool(6500, A4) + [(PLAY, "btn 12"), (PLAY + 4 * BAR - 20, "probe")],
         PLAY + 4 * BAR)
check("SEQ held + A4 (UNGLITCH) after it: none fires", fires(pr) == [0], fires(pr))
pr = run("unglitchundo", [(6000, "btn 11")] + tool(6200, G4) + tool(6500, A4) + UNDO(6800) +
         [(PLAY, "btn 12"), (PLAY + 4 * BAR - 20, "probe")], PLAY + 4 * BAR)
check("UNGLITCH undone: the glitches fire again", fires(pr)[0] >= 1, fires(pr))
pr = run("lanes", [(6000, "btn 11")] + tool(6200, A4) + [(PLAY, "btn 12"), (PLAY + 2 * BAR - 20, "probe")], PLAY + 2 * BAR,
         {"GRIMM_GL": ",".join(f"1.{k}=0xF1" for k in range(1, 17))})
check("UNGLITCH clears a pattern full of glitches", fires(pr) == [0], fires(pr))


# ---- the landscape torn while a glitch fires (THEME GLITCH, HOME; a silent pattern: no tear by loudness)
def frames(name, env, stop):
    ev = [(6000, "btn 8"), (6100, "btn 8"), (6200, "btn 8"), (6300, "btn 8")]   # (HOME's round back to HOME: its frame drawn)
    run(name, ev + [(PLAY, "btn 12"), (stop, "btn 12")], stop + 1500, dict({"GRIMM_THEME": "3"}, **env), fps=4)
    fr = {}
    for p in sorted(OUT.glob(f"{name}-*.ppm")):
        fr[int(p.stem.split("-")[-1]) * 250] = p.read_bytes()
        p.unlink()
    return fr


def land(ppm):                                  # the landscape's rows on the screen (header and slabs left out)
    px = ppm.split(b"\n", 1)[1]                 # ("P6 240 240 255", then the pixels)
    return px[3 * 240 * 30:3 * 240 * 125]


SILENT = {"GRIMM_GL": ",".join(f"{t}.{k}=0x{0xF5 if t == 1 else 0:02X}" for t in (1,) for k in range(1, 17)),
          "GRIMM_MASTER": "0"}
STOP = PLAY + 2 * BAR
ref = frames("homeref", {"GRIMM_MASTER": "0"}, STOP)
gl = frames("homegl", SILENT, STOP)
during = [t for t in gl if PLAY + 400 <= t < STOP and t in ref]
after = [t for t in gl if t >= STOP + 600 and t in ref]
torn = sum(land(gl[t]) != land(ref[t]) for t in during)
check(f"HOME's landscape torn while the lane's glitches fire ({torn} of {len(during)} frames differ)",
      during and torn >= len(during) * 3 // 4, torn)
check("whole again after STOP (the frames as with no glitch)", after and all(land(gl[t]) == land(ref[t]) for t in after),
      [t for t in after if land(gl[t]) != land(ref[t])])

print("glitch page test: " + ("passed" if not bad else "FAILED"))
sys.exit(1 if bad else 0)

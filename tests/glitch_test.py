#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 GL!TCH
"""GL!TCH 3.0's glitch lane in host mode (tests/run_host.sh): a step's glitch sounds on the whole output for the step's
length, past its own chance. Steps' glitches are set with GRIMM_GL ("T.STEP=BYTE": bits 0..3 the glitch, 4..7 the chance).
  - each of the eight glitches is heard while its step plays, and only then (the sound before it the same, to the byte;
    after it, back), in range
  - the chance: 15 fires every time, 0 about one in sixteen
  - a muted track fires none; STOP leaves none sounding
  - saved with the project and loaded again; a project saved before the lane loads with none
  - kept with a slot and recalled with it; COPY / PASTE carry them
  python3 tests/glitch_test.py [build/host/grimm]"""
import array
import math
import os
import subprocess
import sys
import wave
from pathlib import Path

EXE = sys.argv[1] if len(sys.argv) > 1 else "build/host/grimm"
OUT = Path("build/host/glitch_lane")
OUT.mkdir(parents=True, exist_ok=True)
FS = 44100
PLAY = 6600                                     # PLAY pressed here; a 1/16 at 120 BPM: 125 ms
STEP = 125
CHORD = 0x891                                   # three keys held from before PLAY (T1's sound) till the end
NAMES = ["", "STUT 16", "STUT 32", "REVERSE", "TAPE STOP", "CRUSH", "CHOP", "THROW", "DROP"]
bad = 0


def check(what, ok, detail=""):
    global bad
    print(f"  {'ok' if ok else 'FAIL':4s}  glitch lane: {what}" + (f" ({detail})" if detail and not ok else ""))
    bad += not ok


def run(name, ev, end, env=None):
    """-> (the WAV's samples, mono, as int16 pairs averaged; the probes' lines)"""
    path = OUT / f"{name}.txt"
    path.write_text("".join(f"{t} {e}\n" for t, e in sorted(ev, key=lambda x: x[0])) + f"{end} end\n")
    r = subprocess.run([EXE, str(OUT / name), str(path)], capture_output=True, text=True, check=True,
                       env=dict(os.environ, GRIMM_MASTER="1022", **(env or {})))
    with wave.open(str(OUT / f"{name}.wav")) as w:
        a = array.array("h")
        a.frombytes(w.readframes(w.getnframes()))
    return a, [l for l in r.stdout.splitlines() if l.startswith("probe")]


def seg(a, t0, t1):
    return a[2 * (t0 * FS // 1000):2 * (t1 * FS // 1000)]


def rms(x):
    return math.sqrt(sum(v * v for v in x[::3]) / max(1, len(x[::3])))


def diff(a, b, t0, t1):
    x, y = seg(a, t0, t1), seg(b, t0, t1)
    n = min(len(x), len(y))
    return math.sqrt(sum((x[i] - y[i]) ** 2 for i in range(0, n, 3)) / max(1, n // 3))


def fires(probes):
    return [int(p.split(" glitch ")[1].split()[1]) for p in probes]


def now(probes):
    return [int(p.split(" glitch ")[1].split()[0]) for p in probes]


BASE = [(6000, "enc 6 7"), (6300, f"keys {CHORD:#x}"), (PLAY, "btn 12")]   # CHORUS HAZE (a pad), a chord held, PLAY
END = PLAY + 16 * STEP + 400

ref, _ = run("ref", BASE, END)
G5 = PLAY + 4 * STEP                            # step 5's start
for g in range(1, 9):
    if g == 7:                                  # (THROW: a tail, after its step; its effect from a dry track: HOME's FX at 0)
        continue
    a, pr = run(f"g{g}", BASE + [(G5 + 60, "probe")], END, {"GRIMM_GL": f"1.5=0x{0xF0 | g:02X}"})
    before = diff(a, ref, PLAY, G5 - 10)
    during = diff(a, ref, G5 + 5, G5 + STEP)
    peak = max(abs(v) for v in seg(a, PLAY, END - 50))
    check(f"{NAMES[g]}: heard on its step (the sound changed: rms {during:.0f}), nothing before it (to the byte), "
          f"sounding at the probe, in range",
          before == 0 and during > 150 and now(pr) == [g] and peak < 32767,
          f"before {before:.0f}, during {during:.0f}, now {now(pr)}, peak {peak}")
    if g in (1, 2, 3, 5, 6):                    # (the ones with no tail: back to the reference two steps later)
        after = diff(a, ref, G5 + 3 * STEP, G5 + 5 * STEP)
        check(f"{NAMES[g]}: over after its step (two steps on, the reference again: rms {after:.0f})", after < 0.05 * max(1.0, rms(seg(ref, G5 + 3 * STEP, G5 + 5 * STEP))),
              f"after {after:.0f}")

DRY = [(6000, "enc 6 7"), (6100, "enc 5 -100"), (6300, f"keys {CHORD:#x}"), (PLAY, "btn 12")]   # (HOME: KNOB 4, FX, to 0: dry)
dref, _ = run("dryref", DRY, END)
a, pr = run("g7", DRY + [(G5 + 60, "probe")], END, {"GRIMM_GL": "1.5=0xF7"})
before, tail = diff(a, dref, PLAY, G5 - 10), diff(a, dref, G5 + STEP, G5 + STEP + 600)
peak = max(abs(v) for v in seg(a, PLAY, END - 50))
check(f"THROW: the reverb and delay sends full for its step, their tail heard after it (rms {tail:.0f}), nothing before it, "
      f"sounding at the probe, in range", before == 0 and tail > 150 and now(pr) == [7] and peak < 32767,
      f"before {before:.0f}, tail {tail:.0f}, now {now(pr)}, peak {peak}")

# ---- the chance
every = ",".join(f"1.{k}=0xF1" for k in range(1, 17))
_, pr = run("every", BASE + [(PLAY + 16 * STEP * 4 - 20, "probe")], PLAY + 16 * STEP * 4, {"GRIMM_GL": every})
check("chance 15: a glitch on each of 16 steps fires on every step (four bars: 64)", fires(pr) == [64], fires(pr))
rare = ",".join(f"1.{k}=0x01" for k in range(1, 17))
_, pr = run("rare", BASE + [(PLAY + 16 * STEP * 16 - 20, "probe")], PLAY + 16 * STEP * 16, {"GRIMM_GL": rare})
check("chance 0: about one step in sixteen (16 bars, 256 steps: 16 expected, 5 .. 32 accepted)", 5 <= fires(pr)[0] <= 32, fires(pr))

# ---- mute, STOP
MUTE = [(6100, "down 7"), (6150, "keys 0x1"), (6250, "keys 0"), (6300, "up 7")]   # GLO held + F3: T1 muted
_, pr = run("muted", [(6000, "enc 6 7")] + MUTE + [(6400, f"keys {CHORD:#x}"), (PLAY, "btn 12"), (END - 50, "probe")], END,
            {"GRIMM_GL": every})
check("a muted track fires no glitch", fires(pr) == [0], fires(pr))
_, pr = run("stop", BASE + [(G5 + 30, "btn 12"), (G5 + 200, "probe")], G5 + 400, {"GRIMM_GL": "1.5=0xF4"})
check("STOP while a glitch sounds: none left (and it had fired)", now(pr) == [0] and fires(pr) == [1], (now(pr), fires(pr)))

# ---- saved with the project, loaded again; a project from before the lane: none
SAV = OUT / "saves.bin"
SAV.unlink(missing_ok=True)
run("save", [(6000, "enc 6 7"), (7000, "enc 6 1")], 16000, {"GRIMM_GL": "1.5=0xF6,2.9=0x83", "GRIMM_SAVE_OUT": str(SAV)})
_, pr = run("load", BASE + [(END - 50, "probe")], END, {"GRIMM_SAVE_IN": str(SAV), "GRIMM_SAVE_OUT": str(OUT / "s2.bin")})
check("the steps' glitches are saved with the project and play after a power-on", fires(pr)[0] >= 1, fires(pr))
old = Path("tests/data/v3-pregen-saves.bin")
if old.exists():
    _, pr = run("old", BASE + [(END - 50, "probe")], END, {"GRIMM_SAVE_IN": str(old), "GRIMM_SAVE_OUT": str(OUT / "s3.bin")})
    check("a project saved before the lane (GR!MM 3.0's) loads with no glitch", fires(pr) == [0], fires(pr))

# ---- a slot keeps them, recalled with it; COPY / PASTE
SLOT = OUT / "slot.bin"
SLOT.unlink(missing_ok=True)
SAVE_A = [(7000, "down 9"), (7050, "keys 0x80"), (7150, "keys 0"), (7200, "up 9")]   # SAVE held + C4: slot A
run("slotsave", [(6000, "enc 6 7")] + SAVE_A, 16000, {"GRIMM_GL": "1.5=0xF5", "GRIMM_SAVE_OUT": str(SLOT)})
RECALL_A = [(6100, "down 9"), (6150, "keys 0x1"), (6250, "keys 0"), (6300, "up 9")]   # SAVE held + F3: recall A
CLEAR = [(6500, "down 11"), (6550, "keys 0x1"), (6650, "keys 0"), (6700, "up 11")]   # SEQ held + F3: CLEAR (T1's pattern)
_, pr = run("slotclr", [(6000, "enc 6 7")] + CLEAR + [(6800, f"keys {CHORD:#x}"), (PLAY + 400, "btn 12"), (END + 350, "probe")],
            END + 400, {"GRIMM_SAVE_IN": str(SLOT), "GRIMM_SAVE_OUT": str(OUT / "s4.bin")})
_, pr2 = run("slotrec", [(6000, "enc 6 7")] + CLEAR + [(6750, "btn 11")] + [(6800 + t - 6100, e) for t, e in RECALL_A] +
             [(7300, f"keys {CHORD:#x}"), (PLAY + 800, "btn 12"), (END + 750, "probe")], END + 800,
             {"GRIMM_SAVE_IN": str(SLOT), "GRIMM_SAVE_OUT": str(OUT / "s5.bin")})
check("a slot keeps its glitches: the pattern cleared, none fire; slot A recalled, they fire again",
      fires(pr) == [0] and fires(pr2)[0] >= 1, (fires(pr), fires(pr2)))
CP = [(6100, "down 11"), (6150, "keys 0x80"), (6250, "keys 0"), (6300, "up 11"),   # SEQ held + C4: COPY (T1)
      (6400, "enc 1 1"),                                                         # ALGORITHM: T2
      (6500, "down 11"), (6550, "keys 0x200"), (6650, "keys 0"), (6700, "up 11")]   # SEQ held + D4: PASTE (on T2)
_, pr = run("paste", [(6000, "enc 6 7")] + CP + [(6750, "down 7"), (6800, "keys 0x1"), (6850, "keys 0"), (6900, "up 7"),
                                                (7000, f"keys {CHORD:#x}"), (PLAY + 600, "btn 12"), (END + 550, "probe")],
            END + 600, {"GRIMM_GL": "1.5=0xF5"})
check("COPY on T1, PASTE on T2 carries the glitches (T1 muted: T2's fire)", fires(pr)[0] >= 1, fires(pr))

print("glitch lane test: " + ("passed" if not bad else "FAILED"))
sys.exit(1 if bad else 0)

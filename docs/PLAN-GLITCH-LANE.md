# Plan: GL!TCH 3.0 — the glitch lane

Status: **Phases 1–3 built, Phase 4's words written** (on `main`; Phase 1 2026-11-30, Phases 2 and 3 2026-12-03, Phase 4 2026-12-03); the 3.0 release and its test on the FM-1 still to do. Written 2026-11-30 after the FM-1 Firmware Hub feedback on 2.0.2:
*"It is just Grimm with some slight changes, Grimm is better."*

## Why

Measured against GR!MM 2.0.2, the firmware it was forked from, GL!TCH 2.0.2 changes about 600 of ~20,000 lines (3 %):
the screens (`ui.c`, 463), the factory bank (`store.c`, 106), two scales (`scale.c`, 20). The engines, the sequencer,
the effects, GENERATE and PERFORM are GR!MM's, unchanged. GR!MM has since moved to 3.0 (themes, a LEVELS page, DRIVE
as a send, a metronome, a scale per track, GENERATE saved, the newer flash chip). The feedback is fair.

GL!TCH needs one thing GR!MM does not have, that its name promises, and that a player hears in the first minute.

## The idea: glitches written into the sequence

Today the FM-1's glitches (STUTTER, REVERSE, TAPE STOP, the throws, the filters) only happen while a hand holds FX
and a key. GL!TCH 3.0 lets **every step of every track carry a glitch**: when the step plays, the glitch fires on the
output for the step's LENGTH, with a chance of its own. The pattern stutters, reverses, crushes and drops out by
itself, in time, and differently every bar.

Nothing like it is in GR!MM 2.x or 3.0 (checked: their sequencer and PERFORM code have no per-step effects).

### The glitches

| # | Name | What it does, for the step's length | Built from |
|---|---|---|---|
| 0 | — | nothing (every step of every existing project) | |
| 1 | STUT 16 | repeats the last 1/16 | PERFORM's STUTTER |
| 2 | STUT 32 | repeats the last 1/32, a tighter roll | STUTTER, a shorter loop |
| 3 | REVERSE | the last beat backwards | PERFORM's REVERSE |
| 4 | TAPE STOP | the output slows down and stops | PERFORM's TAPE STOP |
| 5 | CRUSH | sample-rate and bit reduction | new, no buffer (a hold and a mask) |
| 6 | CHOP | the output gated in 1/32s | new, no buffer (a gain) |
| 7 | THROW | the reverb and delay sends full | PERFORM's REV + ECHO THROW |
| 8 | DROP | a low-pass closing fast | PERFORM's FILTER DOWN |

They act on the whole output, as PERFORM does: one history buffer exists (0.75 s, `perform.c`), and there is no room
for one a track (below). When two tracks' steps fire at once, the later one wins; a hand on FX overrides the lane.

### On the unit

- **SEQ → GRID → GLITCH → PATTERN SETTINGS:** a new page after GRID, for the selected step: KNOB 1 **TYPE**,
  KNOB 2 **G.CHANCE** (0–100 %), KNOB 3 **AMOUNT** (CRUSH's depth, CHOP's rate, DROP's depth; the others ignore it).
- **The grid** marks a step with a glitch: a pink corner on its square, as the step locks have a mark.
- **Hold SEQ + G4: SCATTER** — puts random glitches on a few of the track's steps (in the spirit of RANDOM and
  MUTATE); **hold SEQ + A4: UNGLITCH** clears them. Both undoable.
- **The landscape** on HOME tears hard while a glitch fires (it already tears with loudness: one more input).
- The editor and the manual get the page; the first-steps guide gets a step.

## The base: GR!MM 3.0, not 2.0.2

Building 3.0 on 2.0.2 would leave GL!TCH a version behind for good. The plan rebases on GR!MM v3.0 first:

- GR!MM 3.0 has **themes** (EYE, BRUTAL, MINIMAL), kept in two bits of the settings: room for exactly one more.
  GL!TCH's landscape becomes the **fourth theme, GLITCH**, and the default — instead of replacing GR!MM's screens.
- 3.0 already supports the newer flash chip.
- What GL!TCH re-applies on 3.0: its name and identity (`FM-1_986`), the factory bank, the scales, the GLITCH theme,
  the hub and docs, then the glitch lane.
- Saves: GL!TCH 2.0.x saves are GR!MM 2.0.2's format, and GR!MM 3.0 loads those. To check with the test projects.

## The cost, measured

- **Saves.** A step is 4 B packed (`store.c`: NOTE 7, CHANCE 7, RATCHET 2, LENGTH 6 bits, then the chord byte): 2 bits
  free, not enough. The step grows to 5 B, a new save version, older versions still loading (as version 5's 3-byte
  steps load today). It fits: the working project grows from 2,592 to 2,848 B of a 4,096 B sector; the four slots
  (with their FM patches) from 10,128 to 11,152 B of 12,240 B (about 1 KiB to spare; to confirm against 3.0's own
  sizes, which may differ).
- **RAM.** `.data + .bss` 86 of 98 KiB used; the pool 342,392 of 344,064 B (1.6 KiB free). So: no new buffer. The
  glitches reuse PERFORM's history; CRUSH and CHOP need a few words of state.
- **CPU.** The lane adds a per-step check in the sequencer tick and, while a glitch plays, the same work as the PERFORM
  trick it uses. To measure on the heaviest scene (the rule: under half the audio block, `docs/RULES.md`).

## Phase 1, as built

- GR!MM v3.0 merged into GL!TCH 2.0.2 (a three-way merge; the conflicts: the flash chip, taken from 3.0; the screens,
  `ui.c`, taken from 3.0 whole, GL!TCH's landscape added as a theme; the web pages' texts).
- **THEME GLITCH** is the fourth theme (GR!MM's numbers kept: 0 EYE, 1 BRUTAL, 2 MINIMAL, 3 GLITCH): EYE's frame and
  pages in GL!TCH's palette, its own HOME (the landscape) and boot. Settings this firmware has not seen (a new FM-1,
  GR!MM's, GL!TCH 2.x's) open on GLITCH once and are marked (bit 7 of the settings' last byte); a THEME chosen later
  is kept. Host mode keeps GR!MM's EYE unless asked (`GRIMM_THEME=3`, `GRIMM_GL_FIRST=1`), so GR!MM's own tests read
  as they were written.
- Proved: with the theme code switched off at compile time, EYE's 194 test frames are byte-identical (the CPU meter
  aside); the reference hashes were remade only for GL!TCH's content (its name, bank, FM patches, the fourth THEME).
- The scales that were only renamed in 2.0 take their names back (NATURAL MINOR, DORIAN, MINOR PENTATONIC); Iwato,
  Whole Tone, Insen and Hirajoshi stay.
- 804 host checks green (GR!MM 3.0's suite and `tests/glitch_theme_test.py`); the browser build boots on GLITCH;
  `build/glitch-3.0-beta.fwsc` builds (identity `FM-1_986`).
- **On a real FM-1** (2026-12-01): installed from the official V15, left to COQUÍ, installed back
  ([TEST-RESULTS-3.0-beta.md](TEST-RESULTS-3.0-beta.md)).
- **Not yet:** the manual, hub texts and README updated for 3.0.
- **For Phase 2:** the image is 570,540 of 581,564 B of flash: about 11 KB left for the lane's code.

## Phase 2, as built

- **A step's byte** (`seq.c` `seq_step_t.gl`, the step 11 bytes in RAM): bits 0–3 the glitch, 4–7 its chance
  ((n + 1) / 16: 15 always, 0 one in sixteen). The AMOUNT knob of the first sketch is left out: each glitch has one
  setting, chosen to be heard within a step (one byte a step, and the slots' sectors have room for no more).
- **Firing** (`seq_glitch`): when a step starts (after its swing), past its chance, whether its note plays or not; for
  the step's LENGTH; the later one wins; a muted track, one a solo leaves out, or one that GENERATEs fires none; STOP
  ends it. A hand on PERFORM's STUTTER, REVERSE or TAPE STOP wins over the lane's.
- **The sound** (`perform.c`): STUT 16, STUT 32 (a 1/32 loop), REVERSE, TAPE STOP (a faster stop, ~0.3 s), DROP (the
  low-pass closing in ~65 ms) through PERFORM's own tricks; THROW through the mix's sends (`grimm.c PF_NOW`); CRUSH
  (held at ~7.35 kHz, the low bits cut) and CHOP (gated in 1/32s on the tempo) new, with no buffer, in and out without
  a click.
- **Saved:** the working project's save version 9 ends with the four lanes (256 B; older versions load with none); a
  slot's lanes sit after the slots' FM patches in the slots' stream (a stream saved before: zeros there, none), apart
  from the slot objects the editor exchanges (their size kept). COPY / PASTE carry them.
- **Editor protocol:** object 9 (the working project) is 2832 B, the lanes at 2576–2831 (`docs/EDITOR_PROTOCOL.md`).
  The editor's settings check accepts the settings' mark (bit 7).
- **Tests:** `tests/glitch_test.py` (each glitch heard on its step and only then, in range; the chance; mute, STOP;
  saves, a project from before, slots, COPY / PASTE) and the suite: 825 host checks; `web/test_web.mjs` against them.
- **Cost:** flash 573,188 of 581,564 B (+2,648; 8,376 left); RAM `.data + .bss` 90,536 of 98,304 B (+1,632); the pool
  +256. CPU not measured on the unit: the lane adds a check a step, and while a glitch sounds the work of the PERFORM
  trick it uses (CRUSH and CHOP: a few operations a sample).
- **Not yet** (then): a way to set a glitch on the unit — Phase 3.

## Phase 3, as built

- **The GLITCH page** (`grimm.c PG_GLITCH`, the last page number, so MIDI LEARN's saved links keep theirs; in SEQ's
  round after GRID): KNOB 1 the selected step's GLITCH (– and the eight), KNOB 2 its CHANCE (6–100 %, the byte's 16
  levels); SELECT moves the step as on GRID; undo, MIDI LEARN (the step learned with the knob) and the step locks
  (SELECT held) as on GRID. The picture is GRID's, its panel the step's glitch, its chance, the glitch sounding NOW and
  the pattern's count. A glitch is first set at 100 %.
- **The grid** (GRID and GLITCH, all four themes: the SEQ pages are EYE's picture in each) marks a step with a glitch
  with a pink corner.
- **SEQ held + G4: SCATTER** — 3 to 5 random steps within STEPS get a random glitch at 25–100 %; **SEQ held + A4:
  UNGLITCH** — the pattern's 64 glitches gone. Undoable (EDIT + OCT-); both keys lit while SEQ is held.
- **HOME's landscape** (THEME GLITCH) tears hard while a lane's glitch sounds: every row may shift, up to 7 cells (by
  loudness: up to 3), drawn at once when one starts and when it ends.
- **The editor:** a step's GLITCH and GLITCH CHANCE, G in the grid; a slot's glitches are new protocol objects 12–15
  (256 B, GET and PUT, checked: a byte naming no glitch is refused), read with IMPORT SLOT, sent and read back after
  SEND TO SLOT, used by PREVIEW, kept in BACKUP (a firmware without them: left out); pattern files keep them as a
  track's `"gl"` (a step still 10 values: GR!MM's editor reads the file).
- **Tests:** `tests/glitch_page_test.py` (the round; the knobs set the step and it fires; undo; the chance; SCATTER,
  UNGLITCH, undone; the landscape torn frame by frame while one fires, whole after STOP); `web/test_web.mjs` (objects
  12–15, SCATTER / UNGLITCH on the virtual FM-1 read through object 9, the pattern file, the page's wiring).
- **Screens:** `docs/screens/glitch.png` (the page), `docs/screens/home-glitch.png` (HOME torn).

## Phase 4, as written

- **The manual** is GR!MM 3.0's (its 3.0 features had not reached GL!TCH's 2.0 manual), with GL!TCH's part put back
  and said as GL!TCH's: the lane (the GLITCH page, the eight glitches, SCATTER / UNGLITCH, combos), THEME GLITCH, the
  bank's names, the scales, the colours, the links. A first section says which is which.
- **Checked, and corrected:** the 44 factory sounds have GR!MM's values exactly; only their names are GL!TCH's. The
  README, hub, `fmhub.json` and deck no longer call them "re-voiced" or "Blade Runner sounds", and the sources go by
  GR!MM's names (VA, FM, SAMPLE …) instead of "Cyber-Analog", "Neon-FM".
- **README:** what GL!TCH is in one paragraph (GR!MM 3.0 plus the lane), the lane's screens, and a table of what is
  GR!MM's and what GL!TCH adds, in place of the old "GR!MM → GL!TCH" table.
- **First steps:** a "Make it glitch" step. **Hub:** a section 00, the glitch lane; *Hear it* is now a pattern
  glitching itself (`tools/gen_hub.py DEMO_GL`). **Deck:** a lane slide, the rest honest about GR!MM.
- **Screens added:** LEVELS, DRIVE, SAVE › GENERATE and HOME / LEVELS in EYE, BRUTAL and MINIMAL (the manual's).

## Phases (each one approved before it starts)

1. **Rebase on GR!MM 3.0.** Re-apply GL!TCH's identity, bank, scales; the landscape as the GLITCH theme. Host tests
   green, the browser build, one install on the FM-1. Release 3.0-beta.
2. **The lane's engine.** The step's glitch byte, the save version, the eight glitches in the audio path, `glitch_test.py`
   (each glitch audible, in time, in range; old projects load with no glitch; CPU under the rule).
3. **The lane on the unit.** The GLITCH page, the grid marks, SCATTER / UNGLITCH, the landscape's tear, the editor's
   field. Screens shot from the firmware.
4. **Words and sound.** Manual, first-steps guide, hub (a demo of a pattern glitching itself), deck, README: honest
   about what is GR!MM's and what is GL!TCH's. Release 3.0, tested on the FM-1 (install, leave, back).

## Also now, before any of it

The README's "GR!MM → GL!TCH" table and parts of the hub, `fmhub.json` and the deck present GR!MM's engines under new
names as if they were GL!TCH's. Until 3.0, the words should say what GL!TCH 2.0 is: GR!MM 2.0 with a neon-noir bank,
scales and screen.

## Open questions

- Is the rebase on 3.0 wanted, or the lane on 2.0.2 first (faster, but still behind GR!MM)?
- Glitches on the whole output (cheap, as planned) or per track (would need RAM the FM-1 does not have — only if a
  smaller history per track proves enough)?
- The eight glitches: the right eight? (A "SKIP" that drops the step's own note, or a pitch jump, are candidates.)

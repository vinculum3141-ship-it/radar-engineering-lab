# Radar Crash-Course TODO

Use this as the **master checklist**. The other docs are reference material; you do not need to read them front-to-back.

> **How we will use this TODO:** work through one block at a time. After each block, refine that block's guide (narrative, given/derived numbers, verification meaning, pitfalls) based on what was confusing or missing, so the course improves as we go.
>
> **Refinement status (top-level note):** **Day 1 Blocks 1–8 are refined** in teaching/test-report style (`lab01.py`–`lab05.py`, `practice/compare.py`, `day1_closed_book_check.py` + companions `01a–01c`, `02a–02c`, `03a–03d`, `04a–04b`, `05a–05d`), with expanded narrative guides, UML-style Mermaid diagrams/boundary tables (KAT-7 column intentionally blank until you fill it in Block 7), worked explain-aloud answers and filled notes. All runs verified here with `.venv/bin/python`, but re-run yourself with a written prediction first. Personal KAT-7/SKA-Low evidence, your own run checkboxes and closed-book score remain intentionally blank for your honest input. Day 2–4 remain working drafts until reached.

> **Lab/script refinement rule (do this for each lab we work through):** when we reach a script/lab, refactor it into teaching + test-report style as we use it.
- Add a top docstring: what it demonstrates, scenario/context, given/assumed values, what it computes, expected lesson.
- Explain key functions/lines in comments (especially NumPy idioms/non-obvious math).
- Print human-readable labeled output (units, counts, percentages/fractions where relevant) so a terminal run is self-explanatory.
- Keep asserts as real checks (with messages), but also print explicit `TEST ... PASS/FAIL` summaries because asserts are silent on success.
- Keep a compact combined assert guard (useful if logic is refactored into a function later).

## How the files fit (read this first)

| File | What it is | How to use it |
|---|---|---|
| `START-HERE.md` | The 3-day schedule (source plan) | Follow it block by block. This TODO expands it into checkboxes. |
| `radar-engineering-worked-manual.md` | Big reference manual (72 topics, 9 stages) | **Do not read whole thing.** Only read the topic numbers named in each block (e.g. "Read 16–18"). |
| `lab01.py` ... `lab10.py` | Small runnable experiments (NumPy) | Run the lab named in the block. **Lab numbers are not block numbers** (e.g. Day 1 Block 4 uses `lab05.py`; `lab04.py` belongs to Day 1 Block 6 DSP). Change one input, predict result, rerun. |
| `lab01a_missing_default.py` | Companion to Lab 01: missing-data default trap (`NaN` -> `0.0`) | Run after `lab01.py` in Block 1 to see how fabricated defaults turn FAIL into PASS. |
| `lab01b_tolerance_change.py` | Companion to Lab 01: relaxing tolerance after results (0.20 m -> 0.30 m) | Run in Block 1 to see how moving the acceptance tolerance changes FAIL to PASS on identical data. |
| `lab01c_availability_drop.py` | Companion to Lab 01: adding 2 more missing observations | Run in Block 1 to see availability-aware rate drop while returned-only rate stays unchanged. |
| `lab02a_tx_power_loss.py` | Companion to Lab 02: doubling `Pt` vs removing loss `L` | Run in Block 2 to see a +3.01 dB parallel shift with unchanged `-12.04 dB/doubling` slope. |
| `lab02b_wavelength_sensitivity.py` | Companion to Lab 02: `lambda^2` sensitivity (10 / 20 / 5 GHz) | Run in Block 2 to isolate the wavelength term and discuss what is held fixed. |
| `lab02c_residual_noise_floor.py` | Companion to Lab 02: removing the 80 m residual + noise floor / SNR | Run in Block 2 to tie the `-3.43 dB` residual to detectability (`-99 dBm` floor, `-89 dBm -> 10 dB SNR`). |
| `lab03a_noise_in_calibration.py` | Companion to Lab 03: additive noise in the calibration reference | Run in Block 3 to see residual gain/phase error and `1/|gain|` noise amplification. |
| `lab03b_phase_vs_delay.py` | Companion to Lab 03: constant phase vs wideband delay (100/200 MHz, 12 ns) | Run in Block 3 to see 72 deg/144 deg wrap, one-tone ambiguity, and phase-slope delay recovery. |
| `lab03c_clipping_irreversible.py` | Companion to Lab 03: injected-level sweep, clipping vs reversible phase offset | Run in Block 3 to see raw peak counts, harmonics, and why inverse gain cannot restore clipped peaks. |
| `lab03d_noise_figure_cascade.py` | Companion to Lab 03: Friis cascade, 3.01 dB loss before vs after 2 dB NF LNA | Run in Block 3 to derive 5.01 dB vs 2.03 dB combined NF and the resulting noise floors. |
| `lab05a_matched_filter_energy.py` | Companion to Lab 05: 2 us vs 20 us LFM at fixed 20 MHz bandwidth | Run in Block 4 to see +10 dB SNR with unchanged 7.50 m compressed lobe. |
| `lab05b_resolution_two_targets.py` | Companion to Lab 05: two-reflector spacing sweep + sampling vs resolution | Run in Block 4 to apply the 3 dB valley criterion around `c/(2B) = 0.9993 m` and see that doubling `fs` only refines the grid. |
| `lab05c_fmcw_doppler_blanking.py` | Companion to Lab 05: FMCW Doppler bias / up-down chirps and pulsed blanking | Run in Block 4 to see `0.15 m` bias at `fD = 2 kHz` and why a 2 us pulse with 3 us blanking hides close targets. |
| `lab05d_fmcw_range_doppler_ambiguity.py` | Companion to Lab 05: FMCW beat bin, slope-error sign, Doppler/up-down, velocity resolution and aliases | Run in Day 1 Block 5 (`300 MHz/80 us`, `12 m` -> `300 kHz`, bin `24`; `+600 Hz @1 kHz -> -400 Hz`). |
| `lab04a_fft_leakage_window.py` | Companion to Lab 04: 7 vs 7.4 cycles, Hann sidelobes vs main-lobe width, zero-padding | Run in Day 1 Block 6 to see 64-point leakage `-16.24 -> -32.27 dBc`, padded lobe `0.875 -> 1.500` bin and `-1.83 dB` SNR loss. |
| `lab04b_axes_and_shift.py` | Companion to Lab 04: cube axes, `fftshift` direction, slow-time DC removal | Run in Day 1 Block 6 to verify Doppler axis shift, sign reversal and static `-43.30 dB` suppression. |
| `day1_closed_book_check.py` | Day 1 Block 8 reworked `MOCK.md` Q1–4 with different numbers + range-vs-amplitude demo | Run in Day 1 Block 8 after attempting the closed-book questions; also supports the 2-minute recording. |
| `MIMO.md` | Day 2 mini-project instructions | Read during Day 2 blocks 2-4. |
| `starter.py` | MIMO exercise you fill in | Edit/complete the 3 marked expressions (Day 2 Block 3). |
| `mimo.py` | MIMO reference/diagnostic script | Run after attempting `starter.py`; use for Day 2 Block 4 experiments. |
| `practice/tasks.py` | 2 coding exercises (range resolution, CA-CFAR) | Complete the functions when scheduled. |
| `practice/check.py` | Auto-check for `practice/tasks.py` | Run: `python3 practice/check.py` (use `--reference` to check the solution runs). |
| `practice/solutions.py` | Solutions for practice tasks | Only look after attempting. |
| `practice/occupancy.py` | Simplified FMCW range-Doppler scenario code | Used in Day 1 Block 6. |
| `practice/compare.py` | DC-removal comparison demo | Run in Day 1 Block 6. |
| `MOCK.md` | Timed 60-min mock interview + answer key | Use on Day 3 (and for rehearsals). Do NOT read answer key during mock. |
| `results.txt` | Scratch space for captured outputs/notes | Optional: record your runs/observations here or in your own notes. |
| `COURSE-REFINEMENT-NOTES.md` | Post-completion course-refinement plan | Ignore until after interview prep is done. |

## Study rhythm (use for every ordinary block)

Each block is **1 hour**. Default split:
- [ ] **15 min** — Read the named manual topics / prompt.
- [ ] **15 min** — Derive the key formula/result on paper.
- [ ] **20 min** — Run/modify the named script; do the experiment.
- [ ] **10 min** — Explain aloud without notes.

For every block, write down:
- [ ] **Prediction** (before running)
- [ ] **Observation** (what actually happened)
- [ ] **Explanation** (why)
- [ ] **Uncertainty** (what you still don't trust/understand)

Daily schedule (8 blocks): **08:00, 09:00, 10:15, 11:15, 13:00, 14:00, 15:15, 16:15**.
Rule: **preserve the final mock even if a lab overruns**.

---

## Setup (do once, before Day 1 Block 1)

- [x] Confirm Python 3 is available: `python3 --version`
- [x] Confirm NumPy works: `python3 -c "import numpy as np; print(np.__version__)"`
- [x] (Only if needed) Create venv: `python3 -m venv .venv && source .venv/bin/activate && python3 -m pip install numpy`
- [x] Smoke test: `python3 lab01.py` (should print `[0.94   0.9792]`)
- [x] Open `START-HERE.md` and keep it visible as the schedule.
- [ ] Have a place for notes (paper/notebook or a notes file) with the 4 fields: prediction / observation / explanation / uncertainty.
- [ ] Keep the **evidence sheet** template handy (see bottom of this file).

**Start here now:** do Setup, then go to **Day 1 — Block 1**.

---

## Day 1 — Trace the signal

**Day 1 pass check (end of day):** (worked derivations and verified numbers are in Blocks 2, 4, 5, 6 and `day1_closed_book_check.py`; tick these yourself after a closed-book attempt)
- [ ] Can predict effects of doubling **range**, **bandwidth**, and **observation time** independently (expect: −12 dB power, half nominal range separation, half Doppler bin spacing, respectively; fixed other relevant parameters).
- [ ] Can explain why **accuracy** can differ from **resolution** (e.g. `lab05d` 1% slope error → 1% range bias vs `0.5 m` bin; `lab04a` padding interpolates without improving resolution).

### Block 1 (08:00) — Baseline / measurement claim
- [ ] Read manual topics **01–03** (in `radar-engineering-worked-manual.md`).
- [ ] Draw the chain: timing reference → transmit waveform → RF path → scatterer → antenna → filter → LNA → mixer → ADC → digital processing → detector → tracker.
- [ ] Label the **observable and units** at each boundary.
- [ ] Mark which points you actually accessed on KAT-7 (be honest/specific).
- [x] Refine `lab01.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab01.py`
- [x] Create and refine `lab01a_missing_default.py` (missing-data default trap demo: `NaN` -> `0.0`, side-by-side reports, explicit tests, compact guard).
- [ ] Run: `.venv/bin/python lab01a_missing_default.py`
- [x] Create and refine `lab01b_tolerance_change.py` (post-hoc tolerance change demo: 0.20 m -> 0.30 m, side-by-side reports, explicit tests, compact guard).
- [ ] Run: `.venv/bin/python lab01b_tolerance_change.py`
- [x] Create and refine `lab01c_availability_drop.py` (availability drop demo: 4 -> 6 missing, side-by-side reports, explicit tests, compact guard).
- [ ] Run: `.venv/bin/python lab01c_availability_drop.py`
- [ ] Define an **acceptance criterion** before observing a result (write it down first).
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 1 guide (work-through notes)
> **Refinement note (Block 1 refined):** Added given/derived arithmetic for 01–03, explicit 95% pass limit and denominator discussion, timing-bias derivation (`3 ns -> 0.45 m`, `±0.20 m -> 1.33 ns`), line-by-line `lab01.py`, three companion demos (`01a_missing_default`, `01b_tolerance_change`, `01c_availability_drop`), UML-style Mermaid signal chain with sine waveform and bandpass/low-pass responses, boundary table (KAT-7 blank), and worked explain-aloud answers + notes. Still to personalise: actual KAT-7 observations in Block 7 and your own pre-run predictions.
**Goal:** get measurement discipline right before radar math. By the end of this block you should be able to answer: *What are we measuring? Under what conditions? What counts as pass/fail? What does the physics model assume?*

**Why this block exists (narrative):** before touching a radar equation or FFT, an engineer writes down the measurement claim. Otherwise you can get a "nice" number and still not know whether it is good, late, missing, or based on the wrong model. This block uses one simple running scenario to make that concrete.

**Running scenario (the problem statement we use in this block)**
- We want to measure the **range (distance)** of a cart moving in an aisle.
- The cart speed is **2 m/s** (given/assumed for this example).
- We need a range report often enough that the cart does not move too far between reports.
- We care about range error in **meters**.
- Later (topic 03) we connect range to radar timing using a monostatic model (`tau = 2R/c`).

This is a teaching scenario, not a real Neways spec. The numbers are small on purpose so the arithmetic is easy.

**Environment**
- Use the venv for runs: `source .venv/bin/activate` or `.venv/bin/python ...`

**Read (15 min) — topics 01–03 (narrative, with where numbers come from)**

**01 — Requirements (what the system must deliver, under stated conditions)**
- Plain meaning: a requirement is a testable promise. It is not "the radar should work well"; it is "measure *this quantity*, in *these units*, under *these conditions*, this often, with *this allowed error*".
- What to write down before acquisition (before taking/accepting data): the problem statement in measurable form.
  - Quantity + unit: range, in meters.
  - Condition/scene: cart crossing an aisle (speed/scene matters).
  - Update rate: how often a report is produced.
  - Allowed error / limit: how wrong is still acceptable.
- Worked example (where every number comes from):
  - Given: cart speed = `2 m/s`.
  - Given choice: report rate = `10 Hz` (10 reports per second).
  - Derived: time between reports = `1/10 = 0.1 s`.
  - Derived: distance moved between reports = `2 m/s * 0.1 s = 0.20 m`.
  - New design need: "limit travel between reports to 0.10 m" (a tighter requirement).
  - Derived required rate: `2 m/s / 0.10 m = 20 Hz`.
- Verification (what it means here): after you run the system, you check the actual report timing. The check is derived from the requirement, not guessed.
  - If requirement is 20 Hz, max allowed gap between reports is `1/20 s = 50 ms`.
  - So verification = log timestamps of successive reports, compute gaps, and confirm the **maximum gap** <= 50 ms (including during load spikes). The 50 ms comes from the 20 Hz requirement.
- Trap: a 20 Hz *average* can still hide a missed report (a 100 ms gap followed by fast reports). That is why the verification says "maximum gap".

**02 — Acceptance criteria (observable pass/fail rule tied to a requirement)**
- Plain meaning: an acceptance criterion is the decision rule you apply to measured results. It turns data into PASS/FAIL.
- It must include the **denominator** (what counts as a trial). This is the key lesson of `lab01.py`.
- Worked example (same cart-measurement context, now judging measurement quality):
  - Given/assumed test run: `100 scheduled observations` (denominator is fixed before judging).
  - Given tolerance from requirement: `|range error| <= 0.20 m` is acceptable.
  - **Pass limit (defined before looking at results):** >=95 of 100 scheduled observations must be within tolerance (95%). This is the acceptance criterion / pass-fail threshold.
  - Observed outcomes: 94 within tolerance, 2 outside tolerance, 4 missing.
  - Pass rate over **all scheduled** observations = `94/100 = 94%` -> **FAIL** (94% is below the 95% pass limit).
  - Pass rate over **returned only** observations = `94/96 = 97.9%` -> would look like PASS, but this hides missing data and uses the wrong denominator.
- Why denominator matters: changing the denominator changes the decision without changing the data. Missing reports are not "free"; they are scheduled observations that produced no usable result.
- Verification (what the manual means): deliberately remove one valid report and confirm the availability-aware rate goes down. This proves your metric is sensitive to missing data.

**03 — Mathematical model (the physics equation + assumptions)**
- Plain meaning: a model is the equation you use to convert a measured quantity into the quantity you care about. Every model has assumptions.
- Radar model used here (monostatic, colocated TX/RX, air, speed `c ≈ 3e8 m/s`):
  - Total path is out and back: `distance_total = 2R`.
  - Delay: `tau = 2R/c`.
  - Inverse (range from delay): `R = c*tau/2`.
- Worked example (numbers):
  - Given: `R = 15 m`, `c = 3e8 m/s`.
  - Derived delay: `tau = 2*15 / 3e8 = 30/3e8 = 1e-7 s = 100 ns`.
  - Given larger path example: 30 m out + 30 m back = 60 m total.
  - Derived delay: `60/3e8 = 200 ns`.
  - Timing bias example (why it matters):
    - Model: `R = c*tau/2`.
    - If the timing chain adds a constant error `delta_tau` (trigger offset, cable delay, clock offset), then measured delay is `tau_meas = tau_true + delta_tau`.
    - The inferred range becomes `R_meas = c*(tau_true + delta_tau)/2 = R_true + c*delta_tau/2`.
    - So range bias is `delta_R = c*delta_tau/2`.
    - For `delta_tau = 3 ns`: extra round-trip path = `c*delta_tau = 3e8 * 3e-9 = 0.9 m`; divide by 2 because radar range is one-way distance = `0.45 m`.
    - Sign: positive `delta_tau` (late/extra delay) makes target look farther away; negative makes it look closer.
- Assumptions to say out loud: same TX/RX location (monostatic), straight path, known `c`, time reference is correct.
- Trap: divide-by-2 fails for bistatic geometry (separate TX and RX) because out and back paths are different lengths.

**How 01-03 connect (so the block is one story)**
- 01 defines the problem/requirement (what range measurement we need, how often, how accurate).
- 02 defines how we judge a batch of range measurements (pass/fail rule, denominator).
- 03 gives the physics link used inside the radar (`delay <-> range`) and shows how timing error becomes range error.
- `lab01.py` is the small coding version of the 02 lesson (denominator/acceptance).

**Derive (15 min) — quick checks on paper (with answers)**
- [ ] `tau = 2R/c` for `R=15 m`, `c=3e8 m/s`:
  - `tau = 2*15/3e8 = 100 ns`.
- [ ] A `3 ns` timing bias becomes how many meters of range error?
  - `delta_R = c*delta_tau/2 = 3e8*3e-9/2 = 0.45 m`.
- [ ] If 4 of 100 scheduled reports are missing and 2 fail tolerance, what is pass rate when denominator is all scheduled observations?
  - Passed = 94, scheduled = 100, pass rate = `94/100 = 94%`.

**Experiment (20 min) — `lab01.py` (line-by-line meaning)**
Code:
```python
import numpy as np
e = np.r_[np.full(94, .08), .25, -.3, np.full(4, np.nan)]
good = np.isfinite(e) & (np.abs(e) <= .20)
rates = [good.mean(), good.sum()/np.isfinite(e).sum()]
print(np.round(rates, 4))
assert rates[0] < .95 <= rates[1]
```

What each part means:
- `e` = 100 scheduled range-error observations (meters).
- `np.full(94, .08)` = 94 measurements with +0.08 m error (within tolerance).
- `.25`, `-.3` = two bad measurements (outside ±0.20 m).
- `np.full(4, np.nan)` = 4 missing measurements (no usable report).
- `good` = finite AND absolute error <= 0.20 m.
- `rates[0] = good.mean()` = passes / all 100 scheduled (missing count as not good).
- `rates[1] = good.sum()/np.isfinite(e).sum()` = passes / 96 returned only.
- The `assert` encodes the lesson: the same data fails the honest criterion and passes the misleading one.

Before running, write your acceptance criterion (this is the point of the block):
- Example: `PASS if >=95% of *all scheduled observations* have |range error| <= 0.20 m. Missing observations count as failures.`

Run:
```bash
.venv/bin/python lab01.py
```

Expected output:
```text
[0.94   0.9792]
```

Interpretation to say aloud:
- "94% passes when I count all scheduled observations, but 97.9% passes when I ignore missing data. The data is identical; the denominator changed the decision."

Change-one-thing experiments (predict first, then run):
- [ ] Replace the 4 missing values with `0.0` (pretend perfect). This makes the metric look better, but is dishonest because missing data was fabricated.
    - Why this happens in practice: some hardware/pipelines cannot represent `NaN` and use `0` (or another default) as a substitute. That silently turns missing data into "perfect" measurements and inflates pass rates.
    - Side effect in this lab: after this change both rates become 98%, so the original combined assert (`all-scheduled < 95% <= returned-only`) will fail. That failure is a signal that you removed the missing-data case by fabricating values, not by improving the measurement.
    - Practical demo: run `.venv/bin/python lab01a_missing_default.py` for a side-by-side report of correct (`NaN`) vs bad default (`0.0`) handling, including the exact numbers (94% FAIL vs 98% PASS).
- [ ] Change limit from `0.20` to `0.30`. Both out-of-tolerance samples become acceptable (`|+0.25| <= 0.30`, `|-0.30| <= 0.30` because the boundary is inclusive), so good count goes 94 -> 96:
    - All-scheduled: `94/100 = 94.00%` (FAIL) -> `96/100 = 96.00%` (PASS)
    - Returned-only: `94/96 = 97.92%` -> `96/96 = 100.00%`
    - Practical demo: run `.venv/bin/python lab01b_tolerance_change.py` for the side-by-side report; lesson = define tolerance before seeing results, otherwise you are moving the goalpost.
- [ ] Add 2 more missing values. The availability-aware rate should drop.
    - Part A (baseline, 4 missing / 100 scheduled): all-scheduled = `94/100 = 94.00%` (FAIL), returned-only = `94/96 = 97.92%`.
    - Part B (+2 missing, 6 missing / 102 scheduled): all-scheduled = `94/102 = 92.16%` (FAIL, lower), returned-only = `94/96 = 97.92%` (unchanged because returned measurements are identical).
    - Practical demo: run `.venv/bin/python lab01c_availability_drop.py`; lesson = report availability separately from conditional accuracy.

**Signal-chain drawing task (UML-style Mermaid diagram + boundary table)**

**Why UML-style objects?** In systems engineering we separate the *things* (sources, signals, components/interfaces, filters, processes, decisions, data) from the *flows between them*. Mermaid flowchart shapes + `«stereotype»` labels give a compact UML-like component/data-flow diagram; each arrow is labelled with the observable and units at that boundary.

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef rf fill:#fff4e5,stroke:#e8710a,color:#111;
    classDef sig fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef dsp fill:#e6f4ea,stroke:#137333,color:#111;
    classDef out fill:#fce8e6,stroke:#c5221f,color:#111;

    CLK["«source»<br/>Timing reference<br/>clock / 1 PPS / trigger"]:::src
    WAVE["«signal»<br/>Transmit waveform<br/>sine tone or LFM chirp"]:::sig
    PA["«component»<br/>RF path<br/>PA, duplexer, cable"]:::rf
    TXA["«interface»<br/>TX antenna"]:::rf
    TGT(["«actor»<br/>Scatterer / target<br/>σ, R, v, θ"]):::rf
    RXA["«interface»<br/>RX antenna"]:::rf
    BPF["«filter»<br/>Bandpass filter<br/>f0, B, IL"]:::rf
    LNA["«component»<br/>LNA<br/>G, NF, P1dB"]:::rf
    MIX["«component»<br/>Mixer + LO<br/>RF to IF / baseband I/Q"]:::rf
    LPF["«filter»<br/>Low-pass / anti-alias<br/>fc, rejection"]:::rf
    ADC["«interface»<br/>ADC<br/>fs, 16-bit I/Q"]:::dsp
    DSP[["«process»<br/>Digital processing<br/>FFT / matched filter / CFAR"]]:::dsp
    DET{{"«decision»<br/>Detector<br/>threshold & Pfa"}}:::dsp
    TRK[["«process»<br/>Tracker<br/>predict / update"]]:::dsp
    RPT[/"«data»<br/>Measurement report<br/>R, v, θ, timestamp"/]:::out

    CLK -->|"t_tx, trigger, sample clock<br/>s, Hz"| WAVE
    WAVE -->|"A·sin(2πf0t + φ)<br/>V, dBm, Hz, rad"| PA
    PA -->|"Pt, EIRP, loss L<br/>dBm, dB, dBi"| TXA
    TXA -->|"outward flux Pt·Gt/(4πR²)<br/>W/m²"| TGT
    TGT -->|"echo flux · σ/(4πR²)<br/>τ = 2R/c, ns; RCS m²"| RXA
    RXA -->|"Pr at port, element phase<br/>dBm, rad"| BPF
    BPF -->|"band-limited RF, IL<br/>Hz, dB"| LNA
    LNA -->|"amplified RF, NF cascade<br/>dB, dBm"| MIX
    MIX -->|"I/Q baseband, image / DC<br/>V or counts, dB"| LPF
    LPF -->|"anti-aliased I/Q<br/>Hz, dB"| ADC
    ADC -->|"complex samples x[n]<br/>counts/LSB, MS/s"| DSP
    DSP -->|"cell power, bin k, fb, fd<br/>linear/dB, Hz, m, m/s"| DET
    DET -->|"detect / no-detect<br/>boolean, Pfa"| TRK
    TRK -->|"x̂, v̂, P, age<br/>m, m/s, m², s"| RPT
    CLK -.->|"coherent timebase<br/>s, ppm"| ADC
```

**Sine waveform (the transmit signal object above, illustrative normalised amplitude vs sample index):**

```mermaid
xychart-beta
    title "Transmit waveform: sine tone A·sin(2πf0t + φ)"
    x-axis "time / sample index" [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    y-axis "amplitude (normalised)" -1 --> 1
    line [0, 0.5, 0.866, 1, 0.866, 0.5, 0, -0.5, -0.866, -1, -0.866, -0.5, 0]
```

**Filter magnitude responses (bandpass RF selection + low-pass anti-alias before ADC, illustrative):**

```mermaid
xychart-beta
    title "Bandpass (RF) and low-pass (anti-alias) magnitude response"
    x-axis "normalised frequency" [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    y-axis "gain (dB)" -45 --> 0
    line [-35, -30, -20, -6, 0, 0, -6, -20, -30, -35, -40]
    line [0, 0, 0, -1, -3, -10, -25, -35, -40, -45, -50]
```

- Bandpass filter: passes the receive band around `f0` with bandwidth `B`, rejects out-of-band interferers and TX leakage; introduces insertion loss and group delay.
- Low-pass / anti-alias filter: removes energy above the ADC Nyquist frequency before sampling so high-frequency content does not fold into band.

**Boundary table (fill in; KAT-7 column left empty for now)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| Timing reference | clock frequency, 1 PPS / trigger pulse time `t_tx`, sample timestamp, inter-report gap `Δt`, relative clock offset/drift | s, ns, Hz, ppm |  |
| Transmit waveform (sine / LFM chirp) | sine amplitude `A`, carrier `f0`, instantaneous phase `φ(t)`; if chirp: slope `S = Δf/Δt`, pulse width `τp`, PRI; TX sample buffer | V, dBm, Hz, rad, Hz/s, s, counts |  |
| RF path (TX) | PA output power `Pt`, cable/connector loss `L`, TX antenna gain `Gt`, EIRP, TX-to-RX leakage | W, dBm, dB, dBi |  |
| Scatterer | round-trip delay `τ = 2R/c`, one-way range `R`, RCS `σ` (aspect/frequency dependent), radial speed `v`, Doppler `fD = 2v/λ`, bearing `θ` | ns, m, m², m/s, Hz, ° |  |
| Antenna (RX) | received power `Pr` at antenna port, incident flux, effective aperture `Gr·λ²/(4π)`, element/channel phase across aperture, cable delay | dBm, W/m², m², rad/°, ns |  |
| Bandpass filter (RF) | centre frequency `f0`, passband `B`, insertion loss, stopband rejection, group delay | Hz, dB, ns |  |
| LNA | linear gain `G`, noise figure `NF`, 1 dB compression point `P1dB`, input-referred noise density, cascaded NF with preceding loss | dB, dBm, dBm/Hz |  |
| Mixer + LO | LO frequency/power, conversion gain/loss, IF/baseband I/Q amplitude and phase, image rejection, DC offset | Hz, dBm, dB, V/counts, rad |  |
| Low-pass / anti-alias filter | cutoff `fc`, passband ripple, stopband attenuation near `fs`, group delay | Hz, dB, ns |  |
| ADC | sample rate `fs`, bit resolution, signed I/Q codes (counts/LSB), full-scale input, clipping/saturation count, effective SNR/ENOB | MS/s, bits, counts, dBm, dB |  |
| Digital processing | complex sample array `x[n]`, FFT/bin index `k`, beat frequency `fb`, matched-filter lag, range `R`, Doppler `fd`/speed `v`, per-channel phase, CFAR noise estimate | counts, bin, Hz, samples/ns, m, m/s, rad, linear/dB |  |
| Detector | cell test statistic, threshold `α · noise mean`, false-alarm probability/rate, detection decision, guard/training cell indices | linear/dB, -, 1/s, boolean, index |  |
| Tracker | state estimate `x̂, v̂`, covariance `P`, Kalman gain `K`, innovation `z − x̂`, track age, missed-detection count | m, m/s, m², -, s, count |  |

Notes: observables are typical measurement points, not a claim that every point is accessible on any one system. Use concrete units ("power at connector, dBm", "sample timestamp, s", "delay, ns", "complex samples, counts/LSB", "range estimate, m"). The KAT-7 column is personal evidence only — leave blank until Block 7, then fill only what you actually accessed.

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why does the denominator matter in acceptance testing?**
  - The acceptance criterion is a decision rule, and the denominator defines *what counts as a trial*. Same measurements, different denominator -> different PASS/FAIL decision.
  - Given/derived numbers from `lab01.py`: 100 scheduled observations, 94 within `|error| <= 0.20 m`, 2 outside (`+0.25 m`, `-0.30 m`), 4 missing (`NaN`). Pass limit defined before the run: `>= 95%` of **all scheduled** observations.
    - All scheduled (honest yield): `94/100 = 94.00%` -> **FAIL** (`94.00% < 95%`).
    - Returned only (conditional accuracy): `94/96 = 97.92%` -> would look like PASS.
  - Missing reports are *scheduled observations that produced no usable result*; they are not excluded for free. Ignoring them conflates two different properties:
    - Availability = `96/100 = 96.00%` (did we get a report at all?)
    - Conditional accuracy = `94/96 = 97.92%` (when we got one, was it within tolerance?)
    - Overall acceptance yield = `94/100 = 94.00%` (both requirements at once)
  - Say it in one sentence: *"The denominator is part of the requirement, so I fix it before the run; otherwise I can turn a FAIL into a PASS without changing the hardware."*
  - Corollaries from the companion scripts: `lab01a_missing_default.py` fabricates `0.0` for the 4 missing values -> `98/100 = 98.00%` PASS (data quality bug); `lab01c_availability_drop.py` adds 2 more missing -> `94/102 = 92.16%` while returned-only stays `97.92%` (availability silently degrades).

- [x] **What does `tau = 2R/c` assume?**
  - It is the monostatic, free-space round-trip propagation model: TX and RX are colocated, the wave travels a straight unobstructed path out and the *same* path back (total `2R`), the propagation medium is homogeneous with known speed `c ≈ 3e8 m/s` (air/vacuum), the target is a point scatterer at one-way range `R`, and the time reference (trigger/TX timestamp vs RX sample timestamp) is correct and shared.
  - Derived numbers to quote: `R = c*tau/2`, so `R = 15 m -> tau = 2*15/3e8 = 100 ns`; a 30 m one-way path gives `200 ns`.
  - Assumptions that break it, and what each does:
    - **Bistatic geometry** (separate TX/RX): out and back paths differ, so `tau = (R_tx + R_rx)/c`; dividing by 2 is wrong.
    - **Timing bias** `delta_tau` in trigger, cable or clock: `tau_meas = tau_true + delta_tau`, so `delta_R = c*delta_tau/2`. For `3 ns`: `delta_R = 3e8 * 3e-9 / 2 = 0.45 m` (positive bias -> target looks farther). To meet `±0.20 m` you need `|delta_tau| <= 2*0.20/3e8 ≈ 1.33 ns`, so the `3 ns` bias in our example already violates the tolerance.
    - **Multipath / non-line-of-sight**: longer reflected path -> range overestimate.
    - **Different medium** (e.g. dielectric, non-air): lower propagation speed than assumed `c` -> range overestimate.
  - Verification meaning: check the model against a known-distance reference target and a calibrated cable/trigger delay before trusting the ±0.20 m tolerance; also confirm the maximum report gap (`<= 50 ms` for the 20 Hz requirement in 01).

- [x] **Name one measurement in the chain where a "good-looking" result could still be wrong.**
  - **Primary example — ADC complex I/Q samples (`counts/LSB`, high SNR, clean sine/chirp return):** the samples can look textbook-clean, yet every derived range is off by `+0.45 m` if the timing chain has a `+3 ns` bias (`delta_R = c*delta_tau/2`). That alone exceeds the `±0.20 m` tolerance from 02, so "clean signal" ≠ "accurate range". Verify by measuring a known range (e.g. 15 m -> expect 100 ns round trip) and calibrating cable/trigger delay; a good-looking waveform cannot reveal a constant time offset.
  - Two more from the same chain, in case you are asked for a second:
    - **Returned-only pass rate (`97.92%`)**: looks good, but hides 4 missing reports (availability `96%`, honest yield `94.00%` FAIL). Verify by logging scheduled vs returned report counts and timestamps.
    - **Missing values replaced by `0.0` default in the data pipeline (`98.00%` PASS)**: looks perfect, but is fabricated data. Verify by preserving `NaN`/null plus a quality flag and checking for sentinel/default values.

**Block 1 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: `lab01.py` has 94 good, 2 out-of-tolerance, 4 missing -> expect `good.mean() ≈ 0.94` (FAIL vs the 95% limit) and `94/96 ≈ 0.9792` (misleading PASS). Replacing missing with `0.0` should push both rates to `98%` PASS; relaxing tolerance to `0.30 m` should make both out-of-tolerance samples pass (`96/100 = 96.00%`); adding 2 missing should lower the all-scheduled rate without changing returned-only. On paper: `R = 15 m -> tau = 100 ns`, `3 ns bias -> 0.45 m` (bigger than the `±0.20 m` tolerance), and `20 Hz` reports at `2 m/s` limit travel to `0.10 m` with a maximum allowed gap of `50 ms`.
- Observation: `.venv/bin/python lab01.py` -> `[0.94, 0.9792]`, all-scheduled FAIL, returned-only apparent PASS; `lab01a_missing_default.py` -> `94.00%` FAIL vs `98.00%` PASS; `lab01b_tolerance_change.py` -> `94.00%` FAIL at `0.20 m` vs `96.00%` PASS at `0.30 m`; `lab01c_availability_drop.py` -> `94.00%` -> `92.16%` (4 -> 6 missing) while returned-only stays `97.92%`. All explicit `TEST ... PASS` checks and combined guards passed. UML-style signal chain + sine waveform + bandpass/low-pass plots + boundary table completed; KAT-7 evidence column intentionally blank.
- Explanation: the acceptance decision depends on the *pre-registered* tolerance, denominator and pass limit, not just the physical data. Fabricating defaults, moving the tolerance after seeing results, or dropping missing from the denominator all change the decision without improving the measurement; availability and conditional accuracy must be reported separately. The physics link `tau = 2R/c` carries its assumptions (monostatic, straight path, known `c`, calibrated timebase), and even a small `3 ns` timing bias maps to `0.45 m` of range error — larger than the `±0.20 m` tolerance — so measurement discipline comes before radar math.
- Uncertainty: which of the 13 boundary observables are actually accessible on KAT-7 (to be filled honestly in Block 7, column left blank for now); whether the real acquisition pipeline substitutes `0` for missing values and what quality flags exist; how cable/trigger delay is calibrated in practice; whether the cart really moves at a constant `2 m/s` and whether multipath/clutter in an aisle causes the 4 missing reports; how the tolerance and 95% limit would be derived from a real customer requirement; and how the FFT / matched filter / CFAR actually produce the range estimate (Blocks 2–6).

#### Block 1 concept note — Timing bias (verbatim; add to manual later)

The monostatic radar model is:

- `tau = 2R/c`  (round-trip delay)
- `R = c*tau/2` (range inferred from delay)

A **timing bias** is a constant offset in the measured delay (from trigger timing, cable/electronics delay, clock offset, etc.):

- `tau_meas = tau_true + delta_tau`

Plug that into the range model:

- `R_meas = c * tau_meas / 2 = c * (tau_true + delta_tau) / 2`
- `R_meas = R_true + c*delta_tau/2`

So the range error caused by timing bias is:

- `delta_R = c*delta_tau/2`

For `delta_tau = 3 ns`:

- extra round-trip distance = `c*delta_tau = 3e8 m/s * 3e-9 s = 0.9 m`
- one-way range bias = `0.9 m / 2 = 0.45 m` (divide by 2 because the signal travels out *and back*, but reported range is one-way)

Sign:
- `+3 ns` (measured late / extra delay) => target appears **0.45 m farther**
- `-3 ns` (early) => target appears **0.45 m closer**

Example: true target at 15 m gives `tau_true = 100 ns`; a +3 ns bias gives `103 ns`, which the radar interprets as `15.45 m`.

### Block 2 (09:00) — Power / link budget
- [x] Read manual topics **16–18**.
- [x] Refine `lab02.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [x] Run: `.venv/bin/python lab02.py` (verified here; re-run with your own prediction before the interview).
- [x] Create and refine `lab02a_tx_power_loss.py`, `lab02b_wavelength_sensitivity.py`, `lab02c_residual_noise_floor.py` in the same style.
- [x] Run all three companion demos (verified here).
- [x] Derive: outward flux `Pt*Gt/(4*pi*R^2)`, return flux factor `sigma/(4*pi*R^2)`, effective area `Gr*lambda^2/(4*pi)`, divide by linear loss -> `Pr = Pt*Gt*Gr*lambda^2*sigma / ((4*pi)^3 * R^4 * L)`.
- [x] Confirm: doubling range costs **12.04 dB** (monostatic, point target, free space).
- [x] Compute: at 290 K, 10 MHz noise bandwidth, 5 dB NF, input noise ≈ `-174 + 70 + 5 = -99 dBm`; a `-89 dBm` input gives **10 dB SNR** before integration (2 dB short of a 12 dB example requirement); max range for 12 dB SNR ≈ **58 m**.
- [x] Distinguish **noise bandwidth** from **sweep bandwidth** (see explain-aloud answer).
- [x] Note: RCS varies with aspect and frequency.
- [x] Explain aloud + notes (worked answers filled below; personalise with your own predictions).

#### Block 2 guide (work-through notes)
> **Refinement note (Block 2 refined):** Built out the full narrative with given/derived numbers for 16–18, step-by-step `R^4` derivation, a dB link-budget waterfall at the RX reference plane, Mermaid power-flow diagram + boundary table (KAT-7 column blank), line-by-line refactored `lab02.py`, three companion demos for the change-one-thing items, worked explain-aloud answers, and filled notes. Runs verified by us with `.venv/bin/python`; re-run yourself with a prediction first, as in Block 1.
**Goal:** build an intuition for why radar signal falls fast with range, and how to compare signal to noise at a named reference plane.

**Why this block exists / connection to Block 1:** Block 1 taught you to state what counts as a measurement before trusting a number, and that `tau = 2R/c` carries assumptions (monostatic, straight path, calibrated timebase). Block 2 asks the next question: *is there enough echo power left at that range to measure anything at all?* A perfect timing model cannot recover a target whose echo sits below the noise floor — and a "missing report" in Block 1's 100 scheduled observations can be caused by low SNR, which is exactly what we learn to budget here.

**Running scenario (continues Block 1's cart in an aisle)**
- The same cart is observed at several ranges (`10, 20, 40, 80 m`) as it moves away.
- Given / assumed parameters (monostatic, free-space, point target; chosen so arithmetic stays easy):
  - Peak TX power `Pt = 1 W` (`+30 dBm`)
  - Antenna gains `Gt = Gr = 10` linear (`+10 dBi` each)
  - Wavelength `lambda = 0.03 m` → frequency `f = c/lambda = 3e8/0.03 = 10 GHz`
  - Target RCS `sigma = 1 m^2` (assumed constant across aspects and ranges — an assumption to challenge later)
  - Additional losses `L = 2` linear (`10*log10(2) = 3.01 dB`: cable, connector, implementation margin)
  - Receiver noise figure `NF = 5 dB`, effective noise bandwidth `B_n = 10 MHz`, ambient `~290 K`
  - Example detection requirement (assumed for this teaching scenario): `SNR >= 12 dB` at the RX input
- **Reference plane:** RX antenna port / receiver input, *before* the LNA. Every power and noise number below is referred to that plane; comparing numbers from different planes is a classic link-budget error.
- Derived detectability question: noise floor is `-174 + 70 + 5 = -99 dBm`, so `12 dB SNR` needs at least `-87 dBm` of echo. Predicted echo is `-56.44 dBm` at 10 m (42.56 dB SNR), `-80.53 dBm` at 40 m (18.47 dB SNR, 6.47 dB margin), but only `-92.57 dBm` at 80 m (6.43 dB SNR) — and the example measurement at 80 m is `-96.00 dBm` (3.00 dB SNR). Solving `-56.44 - 40*log10(R/10) = -87` gives `R ≈ 58 m` as the approximate detection limit under these assumptions.

**Read (15 min) — topics 16–18 (narrative, with where numbers come from)**

**16 — RCS (radar cross-section, `sigma` in m²)**
- Plain meaning: the *equivalent scattering area* an object presents toward the receiver at a particular frequency, aspect angle and polarisation. It is not physical size; a flat metal tray flashes brightly when tilted toward a lamp and goes dark when edge-on.
- Worked example (all numbers given/derived): at fixed range, geometry and gains, a reference reflector with `sigma_1 = 2 m^2` returns `-60 dBm`, and another reflector returns `-66 dBm` (a `-6 dB` difference). Because `Pr ∝ sigma`, `sigma_2 = sigma_1 * 10^((-6)/10) = 2 * 10^(-0.6) = 2 * 0.2512 = 0.502 m^2`.
- Assumptions in that derivation: identical range, gains, reference plane, frequency, polarisation and receiver linearity; background reflections negligible. Otherwise the `-6 dB` could come from the channel, not the object.
- Verification meaning: repeat the measurement at **multiple aspects at the same range and gains**; check receiver linearity (is a 6 dB change really 6 dB at the ADC?) and subtract/measure background reflections. This is why RCS is a *characterised* quantity, not a catalogue constant.

**17 — Radar equation (monostatic, free-space point target)**
- Plain meaning: an accounting of how transmit power spreads out, gets intercepted and re-radiated by the target, spreads back, and is collected by the RX aperture.
- Derivation, step by step (units are the sanity check):
  1. Outward power flux at the target: `Pt*Gt / (4*pi*R^2)` [W/m²]. At `R = 10 m`: `1*10/(4*pi*100) = 7.96e-3 W/m²`.
  2. Intercepted power: flux × `sigma` [W]. With `sigma = 1 m²`: `7.96e-3 W`.
  3. Return flux back at the RX: intercepted / `(4*pi*R^2)` [W/m²]. At 10 m: `7.96e-3/(4*pi*100) = 6.33e-6 W/m²`.
  4. RX effective aperture: `Ae = Gr*lambda^2/(4*pi)` [m²]. With `Gr = 10`, `lambda = 0.03 m`: `10*0.0009/(4*pi) = 7.162e-4 m²`.
  5. Collected power before system loss: `6.33e-6 * 7.162e-4 = 4.533e-9 W`; divide by `L = 2` → `Pr = 2.268e-9 W = 2.27 nW = -56.44 dBm`.
- Compact form: `Pr = Pt*Gt*Gr*lambda^2*sigma / ((4*pi)^3 * R^4 * L)`. With our numbers numerator `= 1*10*10*0.03^2*1 = 0.09`, denominator `= (4*pi)^3 * 10^4 * 2 ≈ 3.969e7` → `2.268e-9 W`.
- Why `R^4`: one `1/R^2` on the way out, a second `1/R^2` on the way back. Doubling range divides power by `2^4 = 16`, i.e. `10*log10(16) = 12.04 dB` (whereas `1/R^2` would only cost `6.02 dB`).
- dB link-budget waterfall at `R = 10 m` (each row is at the named boundary; cumulative is referred to the RX input before LNA):

| Step / boundary | Term | Step (dB) | Cumulative (dBm) |
|---|---|---:|---:|
| TX port | `Pt = 1 W` | +30.00 | +30.00 |
| TX antenna | `Gt = 10` (10 dBi) → EIRP | +10.00 | +40.00 |
| Outward spreading to 10 m | `1/(4*pi*R^2)` | -30.99 | +9.01 (dBm into 1 m²) |
| Target | `sigma = 1 m^2` | 0.00 | +9.01 |
| Return spreading to 10 m | `1/(4*pi*R^2)` | -30.99 | -21.98 |
| RX aperture | `Ae = Gr*lambda^2/(4*pi) = 7.162e-4 m^2` | -31.45 | -53.43 |
| System loss | `L = 2` | -3.01 | **-56.44** |

- Verification meaning: double the range to 20 m and check for `-68.49 dBm` under the same point-scatterer far-field assumptions; compare like quantities (peak-to-peak, average-to-average) at the same reference plane. Use **linear** gains in the equation (`10 dBi = factor 10`, `20 dBi = factor 100`; in dB you add gains and subtract losses).
- Assumptions to say aloud: monostatic (colocated TX/RX), free space / far field, single point scatterer, constant RCS, matched polarisation, known gains and loss, no multipath or clutter.

**18 — Link budget**
- Plain meaning: a table of gains, losses and noise between specified measurement points, in dB, so you can answer "is the echo above the noise floor by enough margin?"
- Thermal noise density at `~290 K`: `-174 dBm/Hz`. Input-referred noise over an effective noise bandwidth `B_n` with receiver noise figure `NF`: `P_noise = -174 + 10*log10(B_n [Hz]) + NF [dB]`.
- Worked examples (given/derived):
  - `B_n = 1 MHz`, `NF = 5 dB`: `-174 + 60 + 5 = -109 dBm`; a `-95 dBm` echo gives `14 dB SNR`, so with a `12 dB` requirement there is `2 dB` margin.
  - `B_n = 10 MHz`, `NF = 5 dB`: `-174 + 70 + 5 = -99 dBm`; a `-89 dBm` input gives `10 dB SNR` — `2 dB` short of the same `12 dB` requirement. Ten times wider noise bandwidth costs exactly `10 dB` of margin.
- Verification meaning: terminate the receiver input with a matched load (e.g. 50 Ω) and compare the measured noise power with the predicted floor **referred to the same plane and bandwidth**; then inject a known signal to check gain and linearity.

**How 16–18 connect (one story)**
- `16` says how strongly this target scatters back toward us (`sigma`), `17` moves power from the TX port through space and the antennas to the RX input (`Pr`), and `18` compares that power to noise at a named reference plane and bandwidth to decide *detectable or not*. Together they turn "the cart did not report at 80 m" into a quantitative question: was the echo below `-87 dBm`, and why (range, RCS aspect, extra loss, or too-wide noise bandwidth)?

**Derive (15 min) — on paper (answers included)**
- [x] Where `R^4` comes from: `Pt*Gt/(4*pi*R^2)` (outward) × `sigma` × `1/(4*pi*R^2)` (return) × `Gr*lambda^2/(4*pi)` (aperture) / `L` → two `1/R^2` factors = `1/R^4`.
- [x] dB drop for doubling range: `10*log10(2^4) = 40*log10(2) = 12.04 dB`.
- [x] Noise floor for `B_n = 10 MHz`, `NF = 5 dB`, `290 K`: `-174 + 10*log10(1e7) + 5 = -99 dBm`; for `-89 dBm` input → `SNR = -89 - (-99) = 10 dB` (2 dB short of 12 dB). Max range for 12 dB SNR ≈ `58 m`.
- [x] Sanity check `10 -> 20 -> 40 -> 80 m`: `-56.44 -> -68.49 -> -80.53 -> -92.57 dBm`, stepping `-12.04 dB` each time.

**Power-flow diagram (UML-style Mermaid, with the dB quantities from Block 1's signal chain)**

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef prop fill:#fff4e5,stroke:#e8710a,color:#111;
    classDef tgt fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef rx fill:#e6f4ea,stroke:#137333,color:#111;
    classDef dec fill:#fce8e6,stroke:#c5221f,color:#111;

    TX["«source»<br/>TX port<br/>Pt = 1 W (+30 dBm)"]:::src
    GT["«component»<br/>TX antenna gain<br/>Gt = 10 (10 dBi)"]:::src
    OUT["«flow»<br/>Outward spreading<br/>Pt*Gt/(4*pi*R^2)"]:::prop
    SIG(["«actor»<br/>Target RCS<br/>sigma = 1 m^2 (aspect!)"]):::tgt
    BACK["«flow»<br/>Return spreading<br/>1/(4*pi*R^2)"]:::prop
    RX["«interface»<br/>RX aperture<br/>Ae = Gr*lambda^2/(4*pi)"]:::rx
    LOSS["«component»<br/>System loss L<br/>3.01 dB"]:::rx
    NOISE["«source»<br/>Noise floor<br/>-174 + 10log10(B_n) + NF"]:::dec
    SNR{{"«decision»<br/>SNR = Pr - P_noise<br/>detect if >= required"}}:::dec

    TX -->|"EIRP = +40 dBm, W / dBm"| GT
    GT -->|"10 m: -30.99 dB spreading<br/>flux 7.96e-3 W/m^2"| OUT
    OUT -->|"intercepted power<br/>7.96e-3 W"| SIG
    SIG -->|"re-radiated, -30.99 dB<br/>return flux 6.33e-6 W/m^2"| BACK
    BACK -->|"Ae = 7.162e-4 m^2 (-31.45 dB)"| RX
    RX -->|"-53.43 dBm before L<br/>W / dBm"| LOSS
    LOSS -->|"Pr = -56.44 dBm at RX input<br/>dBm"| SNR
    NOISE -->|"B_n = 10 MHz, NF = 5 dB<br/>-99 dBm"| SNR
```

**Boundary-to-budget table (KAT-7 column intentionally blank)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| TX port / PA output | peak vs average TX power `Pt`, duty cycle, frequency `f = c/lambda`, VSWR / reflected power | W, dBm, GHz, - |  |
| TX antenna | gain `Gt`, polarisation, beam pattern at target angle, EIRP `Pt*Gt` | dBi, °, dBm |  |
| Outward path | range `R`, spreading `1/(4*pi*R^2)`, atmospheric/obstruction loss | m, dB/m², dB |  |
| Target / scatterer | RCS `sigma` (aspect/frequency/polarisation dependent), orientation, material | m², dBsm, ° |  |
| Return path | spreading `1/(4*pi*R^2)`, multipath / clutter power, fading | dB, dB |  |
| RX antenna | gain `Gr`, effective aperture `Ae = Gr*lambda^2/(4*pi)`, polarisation mismatch | dBi, m², dB |  |
| System loss / reference plane | cable and connector loss, duplexer loss, agreed measurement plane (connector vs ADC code) | dB, dBm, counts |  |
| Receiver noise / LNA | noise figure `NF`, noise temperature, effective noise bandwidth `B_n`, noise floor `-174 + 10log10(B_n) + NF`, gain, P1dB | dB, K, Hz, dBm, dB |  |
| Detection margin | echo `Pr`, SNR `Pr - P_noise`, required SNR, margin, detection probability / false-alarm rate | dBm, dB, dB, -, 1/s |  |

Notes: the dB waterfall is valid only when every term is referred to the **same plane** (here: RX antenna port / receiver input before LNA). KAT-7 entries stay blank until Block 7, then fill only what you actually accessed.

**Experiment (20 min) — `lab02.py` (line-by-line meaning)**
Code structure (refactored into teaching + test-report style):
- `PT_W = 1.0`, `GT = GR = 10.0`, `LAMBDA_M = 0.03`, `SIGMA_M2 = 1.0`, `LOSS = 2.0` — the given parameters; `RANGES_M = np.array([10., 20., 40., 80.])` and `MEASURED_DBM = np.array([-56.5, -68.5, -80.6, -96.0])` — the example measurement set at the same reference plane.
- `predict_received_power(...)`: `numerator = pt_w * gt * gr * lambda_m**2 * sigma_m2` (linear units), `denominator = (4*np.pi)**3 * ranges_m**4 * loss`; NumPy broadcasts the array of ranges so all four powers are computed in one expression; `dbm = 10*np.log10(power_w/1e-3)` converts watts to dBm (divide by 1 mW before the log).
- `residuals_db = MEASURED_DBM - dbm` — in dB, subtraction is a ratio, so a negative residual means the measurement is below prediction.
- `steps_db = np.diff(dbm)` gives the three doubling steps; `expected_step_db = -40*np.log10(2)` is the `R^4` prediction (`-12.04 dB`).
- Report prints a table (range, predicted W/dBm, measured dBm, residual dB) and the observed steps.
- Explicit checks: `TEST 1 PASS` (10 m = 2.27 nW = -56.44 dBm), `TEST 2 PASS` (all steps = -12.04 dB), `TEST 3 PASS` (first 3 residuals within ±0.10 dB, 80 m = -3.43 dB outlier), plus the compact combined guard `assert np.isclose(dbm[0], -56.44, atol=0.01) and np.allclose(steps_db, -40*np.log10(2))`.

Expected output (verified with `.venv/bin/python lab02.py`):
```text
       10 |      2.268e-09 |      -56.44 |      -56.50 |         -0.06
       20 |      1.417e-10 |      -68.49 |      -68.50 |         -0.01
       40 |      8.858e-12 |      -80.53 |      -80.60 |         -0.07
       80 |      5.536e-13 |      -92.57 |      -96.00 |         -3.43
Observed steps (dB): [-12.04 -12.04 -12.04]
TEST 1 / 2 / 3 PASS and COMBINED TEST PASS.
```
Before running, predict the 20 m value from 10 m: `-56.44 - 12.04 = -68.48 dBm` (reported `-68.49 dBm` due to rounding of the exact `-12.0412 dB` step).

Interpretation: `-12.04 dB` per doubling is a **model prediction under fixed assumptions**, not a law of nature. The first three measurements agree within 0.1 dB; the `-3.43 dB` residual at 80 m is a diagnostic clue (reference plane, noise floor / detection bias, RCS aspect, multipath, gain settings) — check those before blaming `R^4`.

Change-one-thing experiments (predict first, then run):
- [x] Double `Pt` or set loss `L=1`; how many dB does output shift?
  - `10*log10(2) = 3.01 dB` at **every** range: `-56.44 -> -53.43 dBm` at 10 m, `-92.57 -> -89.56 dBm` at 80 m. Doubling `Pt` and removing `L = 2` give identical curves; the `-12.04 dB/doubling` slope is unchanged because neither depends on `R`.
  - Practical demo: run `.venv/bin/python lab02a_tx_power_loss.py` (Parts A/B/C with explicit `TEST A/B/C PASS` and combined guard).
- [x] Change wavelength/frequency (keep other terms fixed) and observe sensitivity.
  - `Pr ∝ lambda^2`, so halving `lambda` (`0.03 -> 0.015 m`, `10 -> 20 GHz`) costs `20*log10(0.5) = -6.02 dB` (`-56.44 -> -62.46 dBm` at 10 m, `-92.57 -> -98.59 dBm` at 80 m); doubling `lambda` (`0.06 m`, `5 GHz`) gains `+6.02 dB` (`-50.42 dBm` at 10 m). Step per doubling stays `-12.04 dB`.
  - Caveat to say aloud: this isolates `lambda^2` while holding `Gr` and `sigma` fixed. Effective aperture is `Ae = Gr*lambda^2/(4*pi)`, so with `Gr` fixed the aperture shrinks as `lambda^2`; if physical aperture were fixed instead, `Gr ∝ 1/lambda^2` and the `lambda^2` terms would cancel.
  - Practical demo: run `.venv/bin/python lab02b_wavelength_sensitivity.py`.
- [x] Set a "measured" value equal to prediction at 80 m; what residual do you expect?
  - `0.00 dB` at 80 m (from `-3.43 dB`), and all four residuals then sit within `±0.10 dB` — proving the anomaly was in the measurement, not the propagation exponent.
  - Link-budget tie-in (same script): at `B_n = 10 MHz`, `NF = 5 dB`, floor = `-99 dBm`; `-89 dBm` input → `10 dB` SNR; the 80 m measured `-96.00 dBm` → only `3.00 dB` SNR (below the 12 dB example requirement), while the prediction `-92.57 dBm` → `6.43 dB`.
  - Practical demo: run `.venv/bin/python lab02c_residual_noise_floor.py`.

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why is there an `R^4` term, not `R^2`?**
  - Energy spreads out from the TX antenna over the surface of a sphere of area `4*pi*R^2`, so the flux at the target falls as `1/R^2`. The target intercepts `sigma` m² of that flux and re-radiates it; that echo spreads out over another sphere of area `4*pi*R^2` on the way back, giving a second `1/R^2`. Multiplying gives `1/R^4`; the RX aperture `Gr*lambda^2/(4*pi)` is a fixed collection area at the receive end, not another range-dependent spread.
  - Consequence to quote: doubling range divides received power by `2^4 = 16` = `-12.04 dB` (a one-way `R^2` law would give only `-6.02 dB`). In our lab: `-56.44 -> -68.49 -> -80.53 -> -92.57 dBm` for `10 -> 20 -> 40 -> 80 m`.
  - Caveat: `R^4` belongs to the *monostatic point-target free-space* model. Bistatic geometry has `R_tx^2 * R_rx^2` instead of `R^4`, and extended/clutter scenes can scale differently.

- [x] **What is the difference between noise bandwidth and sweep bandwidth?**
  - **Sweep bandwidth** `B_sweep` is the RF span the transmitter sweeps (FMCW chirp `f_min` to `f_max`); it sets range resolution `Delta_R = c/(2*B_sweep)` and the beat frequencies you see. Example: `B_sweep = 1 GHz` → `Delta_R = 3e8/(2*1e9) = 0.15 m`.
  - **Noise bandwidth** `B_n` is the effective bandwidth over which thermal noise passes into the measurement cell (analog IF/anti-alias filter before the ADC, further narrowed by matched filtering / FFT integration / coherent processing). It sets the noise floor `-174 + 10*log10(B_n) + NF`. Example: `B_n = 1 MHz`, `NF = 5 dB` → `-109 dBm`; if processing narrows the effective cell bandwidth to `1 kHz`, the floor falls by `30 dB` to `-139 dBm`.
  - Why confusing them is expensive: plugging `1 GHz` in place of `1 kHz` overestimates noise by `10*log10(1e9/1e3) = 60 dB`. Conversely, assuming the narrow FFT bin removes noise that was already aliased/clipped in the ADC is equally wrong. Always name the reference plane where `B_n` is defined (analog filter at ADC input vs per-cell after processing).

- [x] **If measured power is 3 dB low at long range, list 3 checks before changing the propagation model.**
  1. **Reference plane and calibration:** is the measurement at the same connector/ADC plane as the prediction? Verify actual `Pt` at the TX port, cable/connector/duplexer loss, `Gt`/`Gr`, mixer conversion gain, and any AGC/gain setting. A missing 3 dB of cable loss is a 3 dB residual with no physics mystery. (Our `L = 2` alone is `3.01 dB` — see `lab02a`.)
  2. **Noise floor, SNR and detection bias:** at long range the echo approaches the floor. With `B_n = 10 MHz`, `NF = 5 dB` → `-99 dBm`; our 80 m measurement `-96.00 dBm` is only `3 dB` above noise, so thresholding/CFAR/peak-picking and noise-floor estimation bias the reported amplitude low (and near-saturation or nonlinearity can distort it too). Terminate the input and measure the floor; repeat with more integration / narrower `B_n`.
  3. **Target and scene:** RCS varies with aspect angle (our `-6 dB` example: `2 m² -> 0.502 m²` from a few degrees of rotation), polarisation, and frequency; multipath can add or cancel; an obstruction or a wrong range estimate (Block 1's `3 ns -> 0.45 m` timing bias) changes the assumed `R`. Repeat across aspects and ranges with a characterised reference target.
  - Only after these checks should you question the propagation model itself (e.g. non-free-space path-loss exponent, bistatic geometry, or extended-target scattering).

**Block 2 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: doubling range should drop power by `10*log10(16) = 12.04 dB`, so from `-56.44 dBm` at 10 m expect about `-68.48 dBm` at 20 m, `-80.52 dBm` at 40 m, `-92.56 dBm` at 80 m; residuals should be near zero for the first three points and negative at 80 m. Doubling `Pt` or removing `L = 2` should shift the whole curve by `+3.01 dB`; halving `lambda` should cost `6.02 dB`; narrowing noise bandwidth from 10 MHz to 1 MHz should drop the floor by `10 dB`. With a `-99 dBm` floor, a `12 dB` SNR requirement needs at least `-87 dBm`, so detection should fail between 40 m and 80 m (≈ 58 m).
- Observation: `.venv/bin/python lab02.py` → `[-56.44, -68.49, -80.53, -92.57] dBm`, steps `[-12.04, -12.04, -12.04] dB`, residuals `[-0.06, -0.01, -0.07, -3.43] dB`; all `TEST ... PASS` and combined guard passed. `lab02a` → +3.01 dB parallel shift for both double `Pt` and `L=1`; `lab02b` → -6.02 dB at 20 GHz, +6.02 dB at 5 GHz; `lab02c` → 80 m residual 0.00 dB when corrected, `-99 dBm` floor at 10 MHz/NF 5 dB, `-89 dBm -> 10 dB SNR`, 80 m measured `-96.00 dBm -> 3.00 dB SNR`.
- Explanation: the radar equation is two `1/R^2` spreads plus an aperture and a loss term, so range dominates (`R^4`) while `Pt`, gains, `sigma`, `lambda^2` and `L` set the level in dB. A link budget only becomes a decision when every term (including noise `-174 + 10log10(B_n) + NF`) is referred to the same plane and bandwidth. A `-3.43 dB` residual at long range is a diagnostic signal (loss, low SNR/detection bias, RCS aspect, multipath), not a reason to discard the model; block-level measurement discipline from Block 1 extends naturally to power and SNR.
- Uncertainty: actual `Pt`, `Gt`, `Gr`, `lambda`, `sigma` of the cart, cable losses and the real reference plane on KAT-7 (leave KAT-7 column blank until Block 7); whether `sigma = 1 m^2` is realistic and how strongly it varies with aspect; what really sets `B_n` (analog IF filter vs FFT/matched-filter cell) and `NF` in the receiver; whether the example `12 dB` SNR requirement reflects a real detection spec; whether the `-3.43 dB` dip in our example comes from noise-floor bias, aspect change or added loss; how clutter/multipath and receiver saturation behave in an aisle (topics 19+ and later blocks).

### Block 3 (10:15) — Receiver / noise figure / impairment
- [x] Read manual topics **21–27**.
- [x] Refine `lab03.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [x] Run: `.venv/bin/python lab03.py` (verified here; re-run with your own prediction before the interview).
- [x] Create and refine `lab03a_noise_in_calibration.py`, `lab03b_phase_vs_delay.py`, `lab03c_clipping_irreversible.py`, `lab03d_noise_figure_cascade.py` in the same style.
- [x] Run all four companion demos (verified here).
- [x] Derive: 3.01 dB passive loss at 290 K before 2 dB NF LNA gives **5.01 dB combined NF** using `F1 + (F2-1)/G1` in linear units (`F = 2 + (1.5849-1)/0.5 = 3.1698`); at 10 MHz that is a `-98.99 dBm` floor.
- [x] Explain why adding gain after clipping cannot recover the waveform (many-to-one saturation; `A=0.60 -> peak stuck at 0.500`, 16.7% amplitude lost, H3 `-23.75 dBc`).
- [x] Contrast with a reversible constant phase offset (`+30 deg -> -30 deg` recovers to `5.69e-17`).
- [x] Experiment: sweep injected level; inspect raw peak counts and harmonics (`lab03c`).
- [x] Explain aloud + notes (worked answers filled below; personalise with your own predictions).

#### Block 3 guide (work-through notes)
> **Refinement note (Block 3 refined):** Built out topics 21–27 as one narrative (time/delay/phase → calibration → receiver cascade → impairments), with given/derived numbers, verification meaning, Mermaid calibration-and-alignment flow + boundary table (KAT-7 blank), line-by-line refactored `lab03.py`, four companion demos (calibration noise, phase vs delay, clipping sweep, Friis cascade), worked explain-aloud answers, and filled notes. Runs verified by us with `.venv/bin/python`; re-run yourself with a prediction first, as in Blocks 1–2.
**Goal:** understand how receiver chain order/impairments affect measurements; separate fixable calibration errors from irreversible distortion.

**Why this block exists / connection to Blocks 1–2:** Block 1 established that the denominator and the timing model `tau = 2R/c` define what a measurement claims; Block 2 established that the echo must clear the noise floor (`-99 dBm` at 10 MHz, NF 5 dB) to exist at all. Block 3 goes *inside the receiver*: before you trust a range or a power number, you must align timestamps, remove known cable/electronic delay, calibrate channel gain and phase, and check that nothing compressed or clipped. A fixed complex gain error is fixable; clipping and noise are not. This is also where the "missing reports" of Block 1 and the "3 dB low residual" of Block 2 often get their real explanation.

**Running scenario (continues the cart radar chain)**
- Same 3-channel receive path after the LNA/mixer/ADC of Block 1's signal chain. We inject known calibration tones and swept levels to characterise the receiver before measuring the cart.
- Given / assumed numbers (chosen for easy arithmetic, matching topics 21–27):
  - Per-channel complex gain: `[1.0∠0°, 0.8∠+20°, 1.1∠-7°]`; reference tone `1.0∠0°`; independent test `0.5∠40°`
  - Front-end noise figure: passive loss `L = 2.0` (`3.01 dB`) + LNA `NF = 2.00 dB`, `B_n = 10 MHz`, `T = 290 K` (`-174 dBm/Hz`)
  - Timing/sync example: `2 ppm` relative clock error over `10 s`; `1 MHz` sample rate; `4 m` cable with propagation speed `2e8 m/s`
  - Phase examples: `100 MHz` tone (`10 ns` period), `200 MHz` tone (`5 ns` period), delay `tau = 12 ns`; convention `h(f) = exp(-j*2*pi*f*tau)`
  - ADC/injected-level sweep: 16-bit full scale `±32767 counts`, linear gain `2.0`, saturation `±1.0` normalised

**Read (15 min) — topics 21–27 (narrative, with where numbers come from)**

**21 — Timing (which time belongs to the observation?)**
- Plain meaning: distinguish the **acquisition/sample timestamp** (when the measurement happened) from the **packet arrival time** (when it was delivered). Both are useful, for different questions.
- Worked example: report captured at `1.000 s` arrives at `1.080 s` (80 ms transport delay). At `2 m/s` (Block 1's cart) the cart moves `2 * 0.080 = 0.16 m` during delivery. Comparing position against arrival time would create a 0.16 m error; use acquisition time for measurement comparisons and arrival time for latency.
- Verification meaning: replay identical data with an added `50 ms` transport delay; after timestamp alignment the measurement residuals must stay unchanged. Also matches Block 1's report-gap check (`max gap <= 50 ms` for a 20 Hz requirement).

**22 — Synchronisation (clocks drift, not just offset)**
- Plain meaning: keep defined timing relationships across devices with a shared clock or repeated markers; a constant offset and a drifting relative frequency error need different corrections.
- Worked example: relative clock error `2 ppm` over `10 s` accumulates `2e-6 * 10 = 20 µs`; at `1 MHz` sample rate that is `20 µs * 1e6 = 20 samples`.
- Timing bias link to Block 1: `delta_R = c*delta_tau/2`; `20 µs` of uncorrected relative clock error would correspond to `3e8 * 20e-6 / 2 = 3000 m` of range error in a monostatic measurement — so synchronisation is not cosmetic.
- Verification meaning: fit marker offset versus time (intercept + slope); check residuals after correcting both offset and drift, at start *and* end of a capture.

**23 — Delay (known instrument delay becomes range bias)**
- Plain meaning: cables and electronics displace a signal in time; remove known instrument delay before converting flight time to range.
- Worked example: `4 m` cable at `2e8 m/s` gives `tau_cable = 4/2e8 = 20 ns` on one traversal. If wrongly interpreted as radar round-trip flight time, `R = c*tau/2 = 3e8 * 20e-9 / 2 = 3 m` of false range. Note the factor depends on whether the cable is in the round-trip path once or twice — be explicit about traversals.
- Verification meaning: insert a second identical cable section and check for another `+20 ns` shift (topic 23), then confirm the corrected known-target range.

**24 — Phase (modulo one cycle; a single tone cannot give delay)**
- Plain meaning: phase is position within a periodic cycle relative to a reference (degrees or radians, modulo `2*pi`).
- Worked examples: `100 MHz` tone has `10 ns` period, so `1 ns` lag = `360° * 100e6 * 1e-9 = 36°`; `12 ns` lag = `432°` observed modulo `360°` as `72°`. But `2 ns` lag also gives `72°` — a single tone cannot resolve whole-cycle ambiguity (see `lab03b`).
- Verification meaning: measure phase at several frequencies and unwrap; for `h(f) = exp(-j*2*pi*f*tau)` the phase slope equals `-2*pi*tau` rad (or `-360*tau` deg/Hz), which recovers the true delay.

**25 — Radar calibration (measure, invert, then verify on independent data)**
- Plain meaning: establish the mapping from known reference values to instrument readings (gain, phase, delay per channel and frequency), save coefficients, apply them, and recheck with *different* data.
- Worked example: a reference `1∠0°` appears as `0.8∠+20°`; the inverse response is `1.25∠-20°`, so multiplying by it recovers `1∠0°` (magnitude `1/0.8 = 1.25`, phase `-20°`). In `lab03.py` the same inverse recovers an independent test `0.5∠40°` on all three channels.
- Trap: never invert a nearly dead channel — if `|gain| = 0.2`, `1/|gain| = 5` amplifies calibration noise fivefold (see `lab03a`).
- Verification meaning: test another signal level and frequency; record corrected gain and phase residuals per channel.

**26 — RF receiver architecture and limitations (Friis cascade + headroom)**
- Plain meaning: filters, amplifiers, frequency conversion and sampling set both the noise floor (weak-signal visibility) and compression/saturation limits (strong-signal tolerance).
- Worked example (topic 26 and our derive item): first stage linear gain `10`, noise factor `2`; following stage noise factor `4` → `F_total = 2 + (4-1)/10 = 2.3 = 3.62 dB`. In our cascade: `3.01 dB` passive loss (`F1 = L = 2.0`, `G1 = 1/L = 0.5`) before `2 dB` NF LNA (`F2 = 1.5849`) → `F = 2 + (1.5849-1)/0.5 = 3.1698 = 5.01 dB`; at `B_n = 10 MHz` the floor is `-174 + 70 + 5.01 = -98.99 dBm` (matching Block 2's `~-99 dBm`).
- Assumptions in Friis: stages at the same physical temperature (`290 K` for the passive loss rule `F = L`), uncorrelated noise sources, available gains and noise factors referred to matched ports.
- Verification meaning: measure weak-signal noise first (terminated input / known small tone), then inject a strong neighbouring tone and find where compression or spurious lines first appear (`P1dB`, ADC full scale).

**27 — Hardware impairments (source vs receiver)**
- Plain meaning: departures from ideal hardware — oscillator phase noise, IQ imbalance/image, TX-to-RX leakage, unequal channel gains — can look like target returns or calibration errors.
- Worked example: desired tone `-20 dBm`, mirror image `-55 dBm` → image rejection `35 dB`; an improved correction lowering the mirror to `-65 dBm` gives `45 dB` rejection (`+10 dB`). But the source generator itself can create spurs/mirrors, so don't automatically blame the receiver.
- Verification meaning: shift the tone relative to receiver centre and repeat with a second source; check whether the unwanted line stays at a fixed offset from the carrier (receiver IQ imbalance/image) or at a fixed absolute RF frequency (source spur / LO harmonic), and confirm the desired tone is unchanged.

**How 21–27 connect (one story)**
- `21–24` establish *when* and *what phase* an observation has: acquisition timestamp, synchronised clocks, known instrument delay, and phase modulo one cycle. `25` turns known responses into per-channel calibration coefficients verified on independent data. `26` explains why noise figure is set at the front end and why headroom must be protected. `27` lists the residual impairments that can masquerade as targets or calibration errors. Together they decide whether a channel's output can be trusted before DSP ever sees it.

**Derive (15 min) — noise figure cascade and timing/phase numbers (answers included)**
- [x] Passive `3.01 dB` loss at `290 K` before LNA: loss factor `L = 2.0` → `F1 = L = 2`, `G1 = 1/L = 0.5`.
- [x] LNA `NF = 2 dB`: `F2 = 10^(2/10) = 1.5849`.
- [x] Combined: `F = F1 + (F2-1)/G1 = 2 + (1.5849-1)/0.5 = 3.1698` → `10*log10(3.1698) = 5.01 dB`; floor at `10 MHz` = `-98.99 dBm`. Interpretation: loss before gain hurts twice (attenuates signal, adds its full loss to NF). Demo: `lab03d_noise_figure_cascade.py` (same loss after a `20 dB` LNA → `2.03 dB` NF, floor `-101.97 dBm`).
- [x] Timing/phase checks: `2 ppm` over `10 s` = `20 µs` = `20 samples` at `1 MHz`; `4 m` cable at `2e8 m/s` = `20 ns` → `3 m` false range if read as round-trip flight time; `1 ns` at `100 MHz` = `36°`; `12 ns` at `100 MHz` = `432° ≡ 72°` (same as `2 ns`); at `200 MHz` = `864° ≡ 144°`; phase slope `-4.32 deg/MHz` → `tau = 12 ns`.

**Receiver alignment / calibration flow (UML-style Mermaid)**

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef imp fill:#fff4e5,stroke:#e8710a,color:#111;
    classDef cal fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef dsp fill:#e6f4ea,stroke:#137333,color:#111;
    classDef bad fill:#fce8e6,stroke:#c5221f,color:#111;

    REF["«source»<br/>Known reference tone<br/>1∠0 deg, per channel"]:::src
    CLK["«source»<br/>Shared clock / marker<br/>2 ppm over 10 s = 20 us"]:::src
    LOSS["«component»<br/>Passive loss before LNA<br/>L = 2 (3.01 dB), F1 = 2"]:::imp
    LNA["«component»<br/>LNA + mixer + ADC<br/>NF = 2 dB, full scale +/-32767"]:::imp
    DELAY["«flow»<br/>Instrument delay<br/>4 m cable -> 20 ns (3 m bias)"]:::imp
    PHASE["«flow»<br/>Complex gain / phase<br/>0.8∠+20 deg; 12 ns -> 72 deg @100 MHz"]:::imp
    CALC[["«process»<br/>Calibration invert<br/>correction = 1/gain"]]:::cal
    CHECK{{"«decision»<br/>Independent verification<br/>level, freq, clipping, image"}}:::cal
    CLEAN[/"«data»<br/>Aligned, calibrated I/Q<br/>counts/LSB, timestamps"/]:::dsp
    CLIP["«risk»<br/>Clipping / noise / spurs<br/>irreversible or source-related"]:::bad

    REF -->|"voltage / dBm, Hz, deg"| LOSS
    LOSS -->|"F = 3.1698 -> NF 5.01 dB<br/>floor -98.99 dBm @10 MHz"| LNA
    CLK -.->|"sample timestamp, s; trigger"| LNA
    DELAY -->|"subtract known tau, ns"| CALC
    PHASE -->|"measured vs reference, complex"| CALC
    LNA -->|"raw I/Q counts, harmonics"| CHECK
    CALC -->|"per-channel coefficients<br/>1.25∠-20 deg"| CHECK
    CHECK -->|"linear, unclipped, aligned"| CLEAN
    CHECK -->|"saturated / noisy / mirrored"| CLIP
```

**Symptom of clipping (recovered peak amplitude saturates at 0.500 after inverse gain):**

```mermaid
xychart-beta
    title "Injected amplitude vs recovered peak after inverse gain (g=2, clip=+/-1)"
    x-axis "Injected amplitude A" [0.1, 0.4, 0.5, 0.6, 0.8]
    y-axis "Recovered peak amplitude" 0 --> 0.9
    bar [0.1, 0.4, 0.5, 0.5, 0.5]
```

**Boundary-to-impairment table (KAT-7 column intentionally blank)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| Timing / sync reference | acquisition timestamp, packet arrival time, marker offset & drift, sample clock rate, relative ppm error | s, µs, Hz, ppm, samples |  |
| Cable / delay path | cable length, propagation velocity, one-way delay `tau`, number of traversals, gain/loss before LNA | m, m/s, ns, dB |  |
| Passive front-end loss | `L`, `F = L`, `G = 1/L` at 290 K, connector/duplexer loss, added NF | linear, dB |  |
| LNA / receiver cascade | stage gains and noise factors `F_i, G_i`, combined `F` (Friis), `P1dB`, compression point | linear, dB, dBm |  |
| LO / mixer / IQ | LO frequency/power, image rejection (dBc), DC offset, IQ gain/phase imbalance, phase-noise skirt | Hz, dBm, dB, dBc/Hz |  |
| Calibration reference | known tone amplitude/phase/frequency, measured response per channel, inverse correction `1/g`, residual gain/phase error | V, dBm, deg, Hz, - |  |
| ADC / saturating stage | full-scale counts, raw peak counts, clipped sample fraction, harmonic levels (dBc), ENOB/SNR | counts, %, dBc, dB |  |
| TX leakage / spurs | TX-to-RX leakage, desired-to-mirror power ratio, source spur vs receiver image position | dBm, dB |  |

Notes: align timestamps before comparing moving targets; subtract known instrument delay before converting to range; calibrate gain/phase at the frequencies you actually use; keep headroom so the linear model remains valid. KAT-7 entries stay blank until Block 7.

**Experiment (20 min) — `lab03.py` (line-by-line meaning)**
- `GAIN_MAG = [1.0, 0.8, 1.1]`, `GAIN_PHASE_DEG = [0.0, 20.0, -7.0]` — given per-channel amplitude and phase errors; `gain = GAIN_MAG * np.exp(1j*np.deg2rad(...))` builds complex gains using Euler's formula `exp(jθ) = cos θ + j sin θ` and `np.deg2rad` for degree→radian conversion.
- `reference = np.ones(3, dtype=complex)` — identical `1∠0°` tone at all three inputs; `measured = reference * gain` is what the receiver produces.
- `correction = reference / measured` = `1/gain`: dividing complex numbers divides magnitudes and subtracts phases, so channel 1 gets `1.25∠-20°` and channel 2 gets `0.909∠+7°`.
- `test = 0.5 * np.exp(1j*np.deg2rad(40.0))` — independent test with *different* amplitude and phase, so passing cannot be faked by returning a constant or the reference; `out = test * gain * correction`.
- Report prints gain/correction/recovered magnitude and phase per channel plus `|out - test|`.
- Explicit checks: `TEST 1 PASS` (correction inverts reference), `TEST 2 PASS` (all channels recover `0.500` at `40.00°`), `TEST 3 PASS` (test is independent), compact guard `assert np.allclose(out, test)` preserved from the original lab.

Expected output (verified with `.venv/bin/python lab03.py`):
```text
Ch |   |g| |  phase g |  |corr| |  corr ph |   |out| | phase out |   |err|
 0 | 1.000 |     0.00 |   1.000 |     0.00 |  0.500 |     40.00 | 0.00e+00
 1 | 0.800 |    20.00 |   1.250 |   -20.00 |  0.500 |     40.00 | 7.85e-17
 2 | 1.100 |    -7.00 |   0.909 |     7.00 |  0.500 |     40.00 | 0.00e+00
TEST 1 / 2 / 3 PASS and COMBINED TEST PASS: out == test on every channel.
```
Interpretation: a constant complex gain error is a linear, reversible impairment — provided the calibration tone was clean and the channel stayed linear at the test level. That is why we now deliberately break those assumptions.

Change-one-thing experiments (predict first, then run):
- [x] Add a small noise term to `measured` and see residual phase/magnitude error after correction.
  - With noise `n` on the calibration measurement, the corrected output error is `n/gain` (noise amplified by `1/|gain|`).
  - Verified (`lab03a_noise_in_calibration.py`, seeded `rng(3)`): `sigma = 0` → exact recovery; `sigma = 0.02` → worst `0.0141` magnitude error and `2.77°` phase error; `sigma = 0.10` → worst `0.0348` and `3.59°`. Part D isolates amplification: same `sigma = 0.10` gives `0.0481` error at `|gain|=1.0` but `0.2345` at `|gain|=0.2` (5× inverse gain).
- [x] Apply correction at one frequency but test with a different "phase slope" (delay) — note why one tone cannot calibrate delay over a wide band.
  - For `tau = 12 ns`: at `100 MHz` lag = `432° ≡ 72°`; at `200 MHz` lag = `864° ≡ 144°`. Applying the 100 MHz constant correction at 200 MHz leaves a `-72°` error. Unwrapping phase across frequency gives slope `-4.32 deg/MHz`, recovering `tau = 12 ns` and correcting both frequencies exactly. Also `tau = 2 ns` gives the same `72°` at 100 MHz (whole-cycle ambiguity).
  - Verified: `lab03b_phase_vs_delay.py`.
- [x] Simulate clipping (limit amplitude) before correction and observe that gain cannot restore clipped peaks.
  - With `g = 2.0` and saturation `±1.0` (`±32767` 16-bit counts): `A = 0.1/0.4/0.5` are unclipped and recover exactly; `A = 0.6` clips `36.7%` of samples, raw peak pinned at `32767 counts`, inverse gain recovers only `0.5000` instead of `0.6000` (`16.7%` lost) with a `-23.75 dBc` 3rd harmonic; `A = 0.8` clips `57.0%` with H3 `-15.37 dBc`. By contrast, a `+30°` constant phase offset on an unclipped `A=0.4` tone is undone to `5.69e-17`.
  - Verified: `lab03c_clipping_irreversible.py`; Friis cascade derive verified in `lab03d_noise_figure_cascade.py`.

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why does front-end loss/noise figure matter so much?**
  - Friis for two stages in linear units: `F_total = F1 + (F2 - 1)/G1`. A passive loss `L` at `290 K` has `F1 = L` and `G1 = 1/L`, so the first stage's loss multiplies the *entire* downstream noise contribution: `F = L + (F2-1)*L = L*F2`, i.e. `NF_total = NF_loss + NF_LNA`. With `L = 2` (`3.01 dB`) before a `2 dB` NF LNA: `F = 2 + (1.5849-1)/0.5 = 3.1698` → `5.01 dB`, so at `10 MHz` the floor is `-174 + 70 + 5.01 = -98.99 dBm`. Moving the same loss *after* a `20 dB` (`G=100`) LNA gives `F = 1.5849 + (2-1)/100 = 1.5949` → `2.03 dB`, floor `-101.97 dBm` — a `2.98 dB` sensitivity difference from component order alone.
  - Physical intuition: loss attenuates the signal before any gain exists, so downstream noise is effectively referred back to a weaker input; conversely, gain *before* loss makes downstream loss negligible by `1/G1`.
  - Design trade-off (topic 26): put low-noise gain early to set NF, but too much early gain reduces headroom (`P1dB` / ADC full scale) for strong nearby interferers.

- [x] **Why can calibration fix a constant phase offset but not clipping?**
  - A constant complex gain `g = |g|e^{jφ}` is an invertible linear map: multiplying by `1/g = (1/|g|)e^{-jφ}` is one-to-one, so no information is lost. In `lab03.py`, `0.8∠+20°` is inverted by `1.25∠-20°` and the independent test `0.5∠40°` is recovered on all channels; a `+30°` phase offset in `lab03c` is undone to `5.69e-17`.
  - Clipping `y = clip(g*x, -1, 1)` is many-to-one: every input above full scale maps to the same saturated sample, so the waveform's peak information is destroyed and new harmonics appear that did not exist before. In `lab03c`, `A=0.60` clips `36.7%` of samples; applying inverse gain `1/2` afterwards yields peak `0.500` instead of `0.600` (`16.7%` lost) and leaves a `-23.75 dBc` 3rd harmonic. Adding more gain later amplifies both the clipped flat top *and* the harmonics.
  - Extra nuance: even linear calibration is limited by noise (`error = n/g`, so `1/|g|` amplification, `lab03a`) and by frequency dependence (a one-tone phase correction fails at another frequency; use phase slope/delay, `lab03b`).

- [x] **What would you measure to separate source impairment from receiver impairment?**
  1. **Change the source, keep the receiver fixed:** repeat with a second known-good generator, and shift the tone relative to receiver centre. If the spurious line/mirror moves with the source or stays at a fixed *absolute RF frequency*, suspect the source (generator spur, harmonic) or LO; if it stays at a fixed *offset from the carrier* (e.g. IQ image), suspect receiver gain/phase imbalance. Topic 27's example: `-20 dBm` desired vs `-55 dBm` mirror = `35 dB` image rejection; improving the mirror to `-65 dBm` gives `45 dB`.
  2. **Level sweep (and spectrum skirt):** source spurs usually scale 1:1 with source level; receiver compression and clipping appear only above `P1dB`/ADC full scale, producing harmonics (e.g. `-23.75 dBc` H3 in `lab03c`) and gain compression. Inspect phase-noise skirt around a clean tone and compare across two sources to separate source phase noise from receiver/LO phase noise.
  3. **Known-path / loopback checks:** inject a characterised reference at the receiver input (terminating antenna port) with matched load to measure the noise floor, gain, delay (insert a second identical cable for `+20 ns`, topic 23), and per-channel calibration residuals at multiple frequencies and levels. If the impairment disappears with the antenna/source removed, it was in the scene or feed; if it remains, it is in the receiver chain.

**Block 3 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: `lab03.py` should recover `0.500∠40°` exactly on all three channels (channel 1 needs `1.25∠-20°`); adding calibration noise should leave residuals scaling with `1/|gain|`; a 12 ns delay should look like `72°` at 100 MHz but `144°` at 200 MHz (so a one-tone correction fails at 200 MHz), while phase slope `-4.32 deg/MHz` recovers `12 ns`; clipping with `g=2` and `±1` saturation should pin the recovered peak at `0.500` for `A >= 0.5` and create harmonics; Friis should give `5.01 dB` NF (`-98.99 dBm` floor) for loss before LNA vs `2.03 dB` for loss after a 20 dB LNA.
- Observation: `.venv/bin/python lab03.py` → magnitudes `[0.5, 0.5, 0.5]`, phases `[40, 40, 40] deg`, `out == test` (`TEST 1/2/3 PASS`, combined guard). `lab03a` → `sigma=0.02` worst `0.0141` mag / `2.77°` phase, `sigma=0.10` worst `0.0348` / `3.59°`, `|g|=0.2` amplifies noise `5x`; `lab03b` → `72°` at 100 MHz, `-72°` residual at 200 MHz with constant correction, `tau=12 ns` recovered from slope, `2 ns` indistinguishable at 100 MHz; `lab03c` → `36.7%` clipped at `A=0.6`, recovered peak `0.5000`, H3 `-23.75 dBc`, phase offset undone to `5.69e-17`; `lab03d` → `F=3.1698` = `5.01 dB`, floor `-98.99 dBm`, vs `2.03 dB` / `-101.97 dBm` if loss follows a 20 dB LNA.
- Explanation: linear complex gain/phase errors are invertible (calibration), but only at the frequency and level where they were measured and only with high calibration SNR; time delay is frequency-dependent (phase slope), and saturation is a nonlinear many-to-one mapping that destroys information and creates harmonics. Noise figure is dominated by the first stages: passive loss before gain adds its full dB to NF, while low-noise gain early sets the floor at the cost of overload headroom.
- Uncertainty: actual channel gains/phases, delay, `NF`/`P1dB`, image rejection, phase noise and ADC full scale on KAT-7 (KAT-7 column stays blank until Block 7); where calibration would be stored and how often it is refreshed with temperature; whether the real calibration tone is injected before or after the LNA; whether non-linearity in our example is dominated by LNA `P1dB` or ADC clipping; how timing/synchronisation is achieved across devices in the real setup; and how receiver impairments interact with clutter/CFAR detection in later blocks.

### Block 4 (11:15) — Pulses / matched filtering / range resolution
- [x] Read manual topics **13–15** and **33–37** (verified here; re-read before the interview).
- [x] Refine `lab05.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab05.py` (verified here; run yourself with a prediction first).
- [x] Create and refine `lab05a_matched_filter_energy.py`, `lab05b_resolution_two_targets.py`, `lab05c_fmcw_doppler_blanking.py` in the same style.
- [ ] Run all three companion demos (verified here).
- [x] Derive: round trip `tau = 2R/c`; 200 ns delay → 30 m.
- [x] Explain: correlating with a known pulse aligns echo energy (equivalent to convolution with conjugate time reversal).
- [x] Derive: bandwidth `B` gives compressed time scale near `1/B`; at 150 MHz ≈ 1 m in range (`c/(2B) = 0.999308 m`).
- [x] Explain why longer coded pulses add energy at fixed peak power (`lab05a`: 10× duration → +10.00 dB output SNR, same ~7.50 m main lobe).
- [x] Complete `range_resolution` in `practice/tasks.py`.
- [x] Check the `range_resolution` assertion of `practice/check.py` (verified: `0.9993081933 m`); full `practice/check.py` passes with `--reference` and will pass without it once `ca_threshold` is implemented in Day 2 Block 5.
- [x] Explain aloud + notes (worked answers filled below; personalise with your own predictions).

#### Block 4 guide (work-through notes)
> **Refinement note (Block 4 refined):** Turned topics 13–15 and 33–37 into one narrative from waveform → delay → matched filter → resolution, with given/derived numbers, explicit `R = c*tau/2` and `c/(2B)` derivations, Mermaid waveform/processing chain and resolution-vs-bandwidth plot, boundary table (KAT-7 blank), line-by-line `lab05.py`, three companion demos (energy vs resolution, two-target resolution vs sampling, FMCW Doppler/blanking), `range_resolution` implementation, worked explain-aloud answers and filled notes. Runs verified by us with `.venv/bin/python`; re-run yourself with a prediction first, as in Blocks 1–3.
**Goal:** connect delay → range (pulsed and FMCW) and bandwidth → resolution (matched filtering / pulse compression), and separate energy (SNR) from resolvability and from display precision.

**Why this block exists / connection to Blocks 1–3:** Block 1 gave the timing law `tau = 2R/c` (`3 ns -> 0.45 m`), Block 2 gave the link budget and noise floor (`-99 dBm` at 10 MHz, NF 5 dB), and Block 3 showed how to align/calibrate the receiver without clipping. Now we ask what the *waveform* must do so an echo can be detected and separated: a transmitted burst gives a time reference, a matched filter turns a long low-peak-power coded pulse into a narrow high-SNR peak, and the waveform bandwidth — not the pulse duration and not the sample rate — sets how close two comparable targets can be before they merge. This is also where "accurate to 1 cm" and "can separate 1 m" must be kept apart.

**Running scenario (continues the cart radar chain)**
- Same stationary reflector at `R = 15 m`, now measured with two waveform families. We also inject two equal reflectors and a moving cart to expose what the clean single-target result hides.
- Given / assumed numbers (chosen to match topics 13–15, 33–37 and `lab05.py`):
  - `c = 3e8 m/s` in `lab05.py`; `c = 299_792_458 m/s` in `practice/tasks.py` and `lab05b` (difference is 0.07%, so `0.999308 m ≈ 1.0 m`)
  - `R = 15 m` → `tau = 2R/c = 100 ns`
  - Pulsed LFM (`lab05`): `fs = 100 MHz`, `N = 200` → `T_p = 2 us`, `S = 10e12 Hz/s`, `B = S*T_p = 20 MHz`, `c/(2B) = 7.50 m`, echo delayed 10 samples
  - FMCW-like (`lab05`): `S = 2e12 Hz/s`, beat `fs = 1 MHz`, `K = 50` (bin `20 kHz` → range bin `1.50 m`), beat tone `200 kHz`
  - Two-target test (`lab05b`): `B = 150 MHz`, `T = 10 us` (`BT = 1500`, `delta_R = 0.999308 m`), `fs = 600` vs `1200 MHz`, criterion: valley ≥ 3 dB below the weaker peak
  - Moving target / blanking (`lab05c`): `f0 = 10 GHz` → `lambda = 0.03 m`, illustrative `fD = 2 kHz`, cart `v = 2 m/s`, `T_p = 2 us` (600 m in space), blanking `2 us TX + 1 us recovery = 3 us`

**Read (15 min) — topics 13–15, 33–37 (narrative, with where numbers come from)**

**13 — Active pulsed radar (time reference and blanking)**
- Plain meaning: transmit finite bursts, measure echo arrival relative to the known transmit time; `R = c*tau/2` for colocated TX/RX (monostatic).
- Worked example: `1 us` round trip → `c*1e-6/2 = 150 m` (after instrument delay correction, Blocks 1/3). A `2 us` pulse occupies `c*T_p = 600 m` in space. With the receiver unavailable during `2 us` TX + `1 us` recovery, the earliest fully observable *leading edge* is at `c*3 us/2 = 450 m`; echoes from closer ranges are partially or wholly lost (`lab05c`).
- Verification meaning: sweep injected delay across the recovery boundary and measure partial-pulse loss; check that matched filtering cannot compress energy the receiver never captured.

**14 — LFM chirp (sweep slope, phase as integral of frequency)**
- Plain meaning: instantaneous frequency rises linearly, `f(t) = f0 + S*t` with slope `S = df/dt`; phase is `phi(t) = 2*pi*integral(f dt)`, so for the baseband complex chirp `tx = exp(j*pi*S*t^2)`.
- Worked example: 2→6 MHz in 20 us → `S = 4e6/20e-6 = 0.2 MHz/us = 2e11 Hz/s`; at `5 us`, `f = 3 MHz`; integrated cycles = average frequency `4 MHz * 20 us = 80`.
- Trap: multiplying instantaneous frequency by `t` would double the slope contribution (`f*t` gives `S*t^2` instead of `S*t^2/2`). Verify by unwrapping phase, differencing adjacent samples and dividing by `2*pi*dt` at interval midpoints.

**15 — FMCW radar (beat = delay + Doppler)**
- Plain meaning: transmit a continuous sweep and mix the delayed echo with a reference copy; for a stationary reflector the beat magnitude is `fb ≈ S*tau`, giving `R = c*fb/(2S)`.
- Worked example: `S = 2e12 Hz/s`, `fb = 200 kHz` → `tau = 200e3/2e12 = 100 ns` → `R = 15 m`. A `2 kHz` additive Doppler term biases the delay-only range estimate by `c*fD/(2S) = 3e8*2e3/(4e12) = 0.15 m`.
- Verification meaning: compare a fixed reflector with a moving cart; one beat alone cannot separate delay from motion, so use consecutive or up/down sweeps and check the mixer sign convention first (`lab05c`).

**33/34 — Correlation and correlator (sliding similarity, complex conjugate)**
- Plain meaning: slide a known reference across the record and score each alignment; for complex signals conjugate one input so equal phase cancels in the product.
- Worked example: reference `[1, -1, 1]` against `[0, 0, 1, -1, 1]` gives fully overlapping dot products `1, -2, 3` at lags `0, 1, 2`; best lag `+2`. Swapping correlation inputs conjugates the result and flips the peak lag sign. Channel A `[1, j]`, B = `jA`: mean(`B * conj(A)`) = `j` → `+90°` relative phase.
- Verification meaning: inject the same signal into both paths; after calibration, zero-lag product must be real and positive. Use magnitude if echo phase is unknown.

**35 — Matched filtering (SNR-optimal alignment; indexing matters)**
- Plain meaning: filter with the time-reversed complex conjugate of the expected signal, `h = tx[::-1].conj()`; this maximises output SNR at exact alignment for a known signal in white noise. Full convolution peak index = `delay_samples + len(tx) - 1`, so `lag = peak_index - len(tx) + 1`.
- Worked example: template `[1, 1, -1, 1]`, exact alignment peak `= 1+1+1+1 = 4`; with independent unit-variance noise at each of 4 taps, output noise variance `= 4`, power SNR `= 4^2/4 = 4 = 6.02 dB` (`lab05a`).
- Verification meaning: check zero-delay input first to lock the `-len(tx)+1` indexing offset, then compare with direct correlation; timing, Doppler or waveform mismatch reduces coherent addition.

**36 — Pulse compression (long energy, narrow response)**
- Plain meaning: transmit a long coded/swept pulse and compress it in the matched filter so peak power stays low while total transmitted energy and output SNR rise.
- Worked example: `20 us` pulse spanning `10 MHz` → `BT = 200`, compressed width ≈ `1/B = 100 ns` ≈ `15 m` in range. Tapering (windowing) lowers range sidelobes that could mask a weak neighbour, at the cost of a wider main lobe and some SNR loss.
- Verification meaning: one strong echo gives peak width and sidelobes; add a weak delayed copy to see whether sidelobes hide it, under identical normalisation.

**37 — Range resolution (bandwidth, criterion, display precision)**
- Plain meaning: the smallest range separation at which two comparable objects can be distinguished *under a stated criterion*; ideal monostatic estimate `delta_R = c/(2B)`.
- Worked example: `B = 100 MHz` → `delta_R = 1.50 m`; to separate equal reflectors about `0.75 m` apart need `B = c/(2*0.75) = 199.86 MHz ≈ 200 MHz`. At `B = 150 MHz`, `delta_R = 0.999308 m`.
- Verification meaning: sweep reflector spacing around `0.75 m`, state the valley-depth criterion (e.g. valley ≥ 3 dB below the weaker peak, `lab05b`), and report the measured valley, not just "two peaks". A `1 cm` display increment is readout precision, not resolution.

**How 13–15 and 33–37 connect (one story)**
`13–14` create the timed, bandwidth-limited transmit waveform (and its blanking constraint); `33–35` compare the echo with a known copy to get delay and maximum SNR; `36` shows why a long coded pulse can be both high-energy and narrow after compression; `37` turns the compressed width into a two-target separation limit `c/(2B)`. `15` reaches the same delay via FMCW beat frequency, but adds the delay–Doppler coupling that a single pulsed beat does not have in the same way.

**Derive (15 min) — delay, bandwidth and energy (answers included)**
- [x] Monostatic round trip: `R = c*tau/2`. For `tau = 200 ns`: `R = 3e8 * 200e-9 / 2 = 30 m`. Conversely `R = 15 m` → `tau = 100 ns`; `1 us` → `150 m`.
- [x] Compressed time scale: a waveform of effective bandwidth `B` has main-lobe width ≈ `1/B` (for rectangular-spectrum LFM, −3 dB width ≈ `0.886/B`), so range width ≈ `c/(2B)` because `dR = c*dtau/2`. At `B = 150 MHz`: `1/B = 6.67 ns` → `c/(2B) = 299_792_458/(3e8) = 0.999308 m ≈ 1.0 m`; `0.75 m` needs `B ≈ 200 MHz` (`199.86 MHz`).
- [x] Conjugate time-reversal: correlating `rx` with `tx` is `sum_n rx[n+k] * conj(tx[n])`; implementing it as full convolution `np.convolve(rx, tx[::-1].conj())` reverses the template in time *and* conjugates it so equal phase terms cancel (`exp(j phi) * exp(-j phi) = 1`) and all `N` aligned samples add coherently. Peak index minus `len(tx)-1` is the delay in samples.
- [x] Longer coded pulse at fixed peak power: peak power `P_peak` fixed, duration `T` grows by 10× → transmitted energy `E = P_peak*T` grows 10× (+10 dB). With `B` fixed, compressed width stays ≈ `1/B` (resolution unchanged). Matched-filter output peak ∝ `N` (coherent sum) while output noise power ∝ `sigma^2*N` (incoherent sum), so power SNR ∝ `N/sigma^2`: +10 dB for 10× longer pulse (`lab05a`: `23.01 → 33.01 dB`, lobe `7.50 m` both times).

**Waveform → range → resolution chain (UML-style Mermaid)**

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef prop fill:#fff4e5,stroke:#e8710a,color:#111;
    classDef dsp fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef out fill:#e6f4ea,stroke:#137333,color:#111;
    classDef bad fill:#fce8e6,stroke:#c5221f,color:#111;

    CLK["«source»<br/>TX time reference<br/>T_p, trigger, tau = 2R/c"]:::src
    WAVE["«source»<br/>Coded waveform<br/>LFM: S = B/T, phi = pi*S*t^2"]:::src
    BLANK["«risk»<br/>TX + recovery blanking<br/>2 us + 1 us -> close echoes lost"]:::bad
    CHAN["«flow»<br/>Propagation + reflector<br/>R = 15 m -> tau = 100 ns"]:::prop
    ADC["«component»<br/>Receive sampling<br/>fs = 100 MHz, complex I/Q"]:::prop
    MF[["«process»<br/>Matched filter / correlator<br/>h = tx[::-1].conj()"]]:::dsp
    FMCW[["«process»<br/>FMCW dechirp + FFT<br/>fb = S*tau (+ fD)"]]:::dsp
    EST[/"«data»<br/>Range estimate<br/>R = c*tau/2; R = c*fb/(2S)"/]:::out
    RES[/"«data»<br/>Resolution & SNR<br/>delta_R = c/(2B); SNR ~ N/sigma^2"/]:::out

    CLK -->|"pulse start time, s"| WAVE
    WAVE -->|"TX burst, B, T_p, BT"| BLANK
    BLANK -->|"open receiver window, us"| ADC
    WAVE -->|"reference copy, complex"| CHAN
    CHAN -->|"delayed echo, tau in ns"| ADC
    ADC -->|"rx samples, N + delay"| MF
    WAVE -.->|"template tx"| MF
    ADC -.->|"mixed beat, 200 kHz"| FMCW
    MF -->|"peak lag 10 -> 100 ns"| EST
    FMCW -->|"beat 200 kHz -> 100 ns"| EST
    MF -->|"main lobe 1/B, peak N"| RES
    FMCW -->|"range bin c/(2S*K/fs_b)"| RES
```

**Nominal range resolution vs bandwidth (`delta_R = c/(2B)`, `c = 299_792_458 m/s`):**

```mermaid
xychart-beta
    title "Nominal range resolution c/(2B) vs waveform bandwidth"
    x-axis "Bandwidth B (MHz)" [50, 100, 150, 200, 300]
    y-axis "delta_R (m)" 0 --> 3.2
    line [2.998, 1.499, 0.999, 0.749, 0.500]
```

**Waveform-to-resolution boundary table (KAT-7 column intentionally blank)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| TX timing / trigger | pulse start time, PRI/PRF, round-trip delay `tau`, blanking window | s, µs, Hz |  |
| TX waveform | pulse width `T_p`, chirp slope `S = df/dt`, effective bandwidth `B`, `BT`, peak power, phase `pi*S*t^2` | us, Hz/s, MHz, W, rad |  |
| Propagation / reflector | range `R`, echo delay `2R/c`, RCS `sigma`, Doppler `fD = 2v/lambda` | m, ns, m², Hz |  |
| Receive / ADC | sample rate `fs`, complex I/Q samples, ADC full scale, clipped fraction | MS/s, counts, % |  |
| Correlator / matched filter | template length `N`, peak lag, correlation magnitude/phase, sidelobe level (dBc) | samples, dBc, - |  |
| FMCW mixer / dechirp | chirp slope `S`, beat frequency `fb`, FFT bin spacing, up/down beat pair | Hz/s, kHz, Hz |  |
| Resolution / estimator | −3 dB main-lobe width, valley depth between two peaks, `c/(2B)`, displayed readout increment | ns, m, dB |  |

Notes: `tau = 2R/c` converts delay to range once instrument delay is calibrated (Block 3); `c/(2B)` is a *separability* scale tied to a detection criterion, whereas estimate variance can be far smaller than `c/(2B)` for a high-SNR isolated target; blanking and Doppler coupling are waveform-level limits that DSP cannot undo once data is lost or aliased. KAT-7 entries stay blank until Block 7.

**Experiment (20 min) — `lab05.py` (line-by-line meaning)**
- `c = 3e8`, `fs = 100e6`, `N = 200`, `S_pulse = 10e12`: `t = np.arange(N)/fs` gives sample times `0 … 1.99 us`, so `T_p = 2.0 us` and `B = S_pulse*T_p = 20 MHz`; `tx = np.exp(1j*np.pi*S_pulse*t**2)` is the complex baseband LFM chirp (phase is the integral of instantaneous frequency).
- `rx = np.pad(tx, (10, 25))`: 10 leading zeros = `100 ns` echo delay = `15 m`, 25 trailing zeros let the convolution finish; no noise, no scale/amplitude loss (matches Block 2's ideal free-space assumptions only by construction).
- `y = np.convolve(rx, tx[::-1].conj())`: matched filter; `tx[::-1]` reverses time, `.conj()` cancels the echo phase, giving a coherent peak of amplitude `N = 200` at index `10 + 200 - 1 = 209`; `lag = abs(y).argmax() - len(tx) + 1 = 10`, `tau_pulsed = 10/100e6 = 100 ns`, `range_pulsed = 15.000 m`.
- `S_fmcw, fb_fs = 2e12, 1e6`, `K = 50`: `beat = np.exp(2j*np.pi*200e3*np.arange(K)/fb_fs)` is a `200 kHz` beat tone; `np.fft.fftfreq(K, 1/fb_fs)[abs(np.fft.fft(beat)).argmax()]` finds its peak at `200 kHz` (bin spacing `20 kHz`, range bin `1.50 m`); `tau_fmcw = f/S = 100 ns`, `range_fmcw = 15.000 m`.
- Report prints given/derived parameters and both mechanisms; `TEST A/B/C PASS` plus compact guard `assert np.allclose(ranges, 15)` preserved from the original lab.

Expected output (verified with `.venv/bin/python lab05.py`):
```text
Matched-filter lag = 10 samples -> tau = 100 ns -> R = 15.000 m
beat peak = 200000 Hz -> tau = fb/S = 100 ns -> R = 15.000 m
TEST A / B / C PASS and COMBINED TEST PASS: ranges = [15. 15.] m.
```
Interpretation: two physically different mechanisms return the same 15 m by construction; that does **not** prove equal resolution (`7.50 m` vs `1.50 m` bin here), noise robustness, Doppler immunity, or minimum observable range.

**Change-one-thing experiments (predict first, then run):**
- [x] Extend the pulse 10× at the same peak amplitude and bandwidth — does resolution change?
  - `lab05a_matched_filter_energy.py`: `T = 2 us (N=200, BT=40)` vs `20 us (N=2000, BT=400)`, both `B = 20 MHz`, `sigma^2 = 1.0`, 10-sample delay. Matched-filter peak `200 → 2000`, noise std `21.1 → 69.5` (`sqrt(10)`×), output power SNR `23.01 → 33.01 dB` (+10.00 dB), while the −3 dB compressed lobe stays `50 ns = 7.50 m` = `c/(2B)`. Warm-up topic 35 template `[1,1,-1,1]`: peak `4`, noise power `4`, SNR `6.02 dB`.
- [x] Sweep two-reflector separation around `delta_R = c/(2B)` and change sampling rate — what actually resolves them?
  - `lab05b_resolution_two_targets.py` (`B = 150 MHz`, `T = 10 us`, `BT = 1500`, `delta_R = 0.999308 m`, criterion: valley ≥ 3 dB below weaker peak): `dR = 0.50 m → 0.00 dB` (merged), `0.75 → -2.15 dB` (merged), `1.00 → -69.54 dB`, `1.50 → -7.63 dB`, `2.00 → -57.49 dB` (resolved). Valley depth ripples with sample phase and LFM sidelobes, so always state the criterion. `0.75 m` needs `B = 199.86 MHz ≈ 200 MHz`. Doubling `fs` `600 → 1200 MHz` halves the display grid (`0.250 → 0.125 m`) while the −3 dB lobe stays `~0.75–0.87 m` (theory `0.886*c/(2B) = 0.885 m`): sampling does not fix physical resolution.
- [x] Add motion to FMCW and shorten pulsed blanking — what breaks?
  - `lab05c_fmcw_doppler_blanking.py`: `fD = 2 kHz` → `0.15 m` bias; cart `2 m/s` at `10 GHz` → `fD = 133.33 Hz` → `0.010 m` at `S = 2e12` but `0.100 m` at `S = 2e11` (10× smaller slope, 10× bigger bias). Up/down beats `198/202 kHz` average to `200 kHz` → true `15 m`, half-difference gives `fD = 2 kHz` (`|v| = 30 m/s`). Pulsed: `T_p = 2 us = 600 m` in space, blanking to `3 us`, earliest fully observable leading edge `450 m`; observable echo fraction = `clip((tau + T_p - 3 us)/T_p, 0, 1)` → `0%` at `15/150 m`, `25/50/75%` at `225/300/375 m`, `100%` at `>= 450 m`.

**Coding task — `practice/tasks.py` `range_resolution` (completed)**
- Implemented `return c / (2 * bandwidth_hz)` (with the passed `c = 299_792_458.` default), no reference to `practice/solutions.py`.
- Verified the `practice/check.py` assertion directly: `range_resolution(150e6) = 0.9993081933 m` PASS; `.venv/bin/python practice/check.py --reference` passes both checks. Running `practice/check.py` without `--reference` will report `NotImplementedError` on `ca_threshold` until Day 2 Block 5.

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why does matched filtering use conjugate time-reversal?**
  - We want to score similarity between the received echo and a known transmitted waveform at every shift. The inner product `sum_n rx[n+k] * conj(tx[n])` is maximal when the echo aligns with the template and has the same phase; conjugating cancels the phase `exp(+j phi) * exp(-j phi) = 1` so the samples add coherently. Full convolution with the reversed conjugate template `h = tx[::-1].conj()` computes exactly this sliding inner product (correlation), and for white noise it is the linear filter that maximises output SNR at the alignment instant (topic 35).
  - Concretely in `lab05.py`: `N = 200`, aligned peak `200`, noise output std `sigma*sqrt(N)`; in `lab05a` `sigma^2 = 1` gives SNR `N = 200 = 23.01 dB` for the short pulse. Indexing matters: full convolution peak is at `delay + N - 1`, so subtract `N - 1` to get the true lag (`10` samples → `100 ns` → `15 m`). Swapping the inputs of correlation conjugates the result and flips the lag sign, so verify sign with a known delayed copy.

- [x] **Why does bandwidth control range resolution, not pulse length alone?**
  - Range resolution is about distinguishing two *delays*. A monostatic round trip maps delay to range as `dR = c*dtau/2`, so two echoes separated by `delta_R` differ in delay by `2*delta_R/c`. After matched filtering, the width of the compressed response is set by the waveform's effective bandwidth: roughly `1/B` (−3 dB width ≈ `0.886/B` for a rectangular-spectrum LFM), hence `delta_R = c/(2B)`. Pulse duration `T` and bandwidth `B` are independent design axes linked only by the time–bandwidth product `BT` for a given modulation slope `S = B/T`.
  - `lab05a` demonstrates the separation directly: 10× longer pulse at constant `B = 20 MHz` raises SNR by +10 dB while the −3 dB lobe stays `50 ns = 7.50 m`. `lab05b` shows `B = 150 MHz` gives `delta_R = 0.9993 m`, `0.75 m` needs `~200 MHz`, and doubling the ADC sample rate only refines the display grid (`0.250 → 0.125 m`) without shrinking the `~0.9 m` main lobe. Resolution also needs a stated criterion: our 3 dB valley test merges `0.75 m` (`-2.15 dB`) and resolves `1.00 m` (`-69.54 dB`), while a fainter second target would be harder to separate regardless of `B`.

- [x] **What does "same range estimate" not prove?**
  - In `lab05.py` both the pulsed matched filter and the FMCW beat return `15.000 m` for a noise-free stationary target — that only verifies the delay-to-range algebra on one clean point, not engineering equivalence.
  - Counter-examples from our demos and limits: (1) *resolution*: `7.50 m` pulsed vs `1.50 m` FMCW range bin in `lab05`; (2) *energy/SNR*: long coded pulse adds `+10 dB` (`lab05a`), so a short pulse with the same peak power may not clear the `-99 dBm` noise floor of Block 2 at longer range; (3) *minimum range / blanking*: `2 us` pulse + `1 us` recovery loses echoes inside `450 m` (`lab05c`), while FMCW has no transmit blanking but has a beat-frequency/ADC limit at very short range; (4) *Doppler coupling*: FMCW beat mixes `S*tau` and `fD = 2v/lambda` (`0.15 m` bias at `fD = 2 kHz`, `lab05c`), needing up/down or consecutive sweeps; (5) *accuracy vs resolution*: with high SNR, interpolation can locate a single isolated peak to much better than `c/(2B)`, while two comparable targets `0.5 m` apart remain merged; (6) *ambiguity*: PRF-limited unambiguous range in pulsed radar and sweep periodicity in FMCW are not tested by one target; (7) *real hardware*: calibration, phase noise, clipping and clutter (Blocks 2–3 and Day 2) can dominate the ideal noise-free result.

**Block 4 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: `lab05.py` should return lag `10` = `100 ns` → `15 m` and beat `200 kHz` → `15 m`; a 10× longer pulse at fixed `B` should boost SNR by `10 dB` without narrowing the lobe; `B = 150 MHz` should give ≈ `1 m` resolution, so `0.5/0.75 m` stay merged while `>= 1 m` separate, and doubling `fs` should not improve that; a `2 kHz` Doppler should bias FMCW range by `0.15 m`, and a `2 us` pulse with `3 us` blanking should hide echoes closer than `450 m`.
- Observation: `.venv/bin/python lab05.py` → lag `10`, beat `200000 Hz`, `Ranges (m) [15. 15.]` (`TEST A/B/C PASS`, combined guard). `lab05a` → warm-up SNR `6.02 dB`; `2/20 us` pulses give SNR `23.01/33.01 dB` (+10.00 dB), peak `200/2000`, noise std `21.1/69.5`, −3 dB lobe `50 ns = 7.50 m` in both. `lab05b` → `delta_R = 0.999308 m`, `B(0.75 m) = 199.86 MHz`; valleys `0.00/-2.15/-69.54/-7.63/-57.49 dB` for `dR = 0.5/0.75/1.0/1.5/2.0 m`; `fs` `600 → 1200 MHz` grid `0.250 → 0.125 m`, lobe `0.749 → 0.874 m` (theory `0.885 m`). `lab05c` → `fD = 2 kHz` bias `0.15 m`, cart `133.33 Hz` → `0.010/0.100 m` by slope, up/down average `15 m` and `|v| = 30 m/s`; blanking `0/0/25/50/75/100/100%` observable at `15/150/225/300/375/450/600 m`. `practice/tasks.py` `range_resolution(150e6) = 0.9993081933`.
- Explanation: matched filtering is coherent addition against a known template, so it maximises SNR and converts delay into a peak whose width is set by bandwidth `B`, while energy grows with duration `T` at fixed peak power. Range resolution `c/(2B)` is a two-target separability scale requiring a stated criterion; sample rate only sets the grid, and peak-position precision is a different quantity. FMCW replaces direct delay measurement with beat-frequency estimation (`fb = S*tau`), which is sensitive to Doppler, while pulsed radar must open the receiver fast enough to see close targets.
- Uncertainty: actual KAT-7 waveform (pulsed vs FMCW), `B`, `T_p`, `S`, PRF, blanking/recovery window, beat sample rate and FFT length (KAT-7 column stays blank until Block 7); what resolution criterion the real system's detector uses (3 dB valley vs Rayleigh vs super-resolution); whether the real chirp is amplitude-tapered (sidelobes vs main-lobe widening); how Doppler is handled on moving-cart data; how much the `c = 3e8` vs `299_792_458 m/s` difference matters at `15 m` (`~0.01 m`); and how range resolution interacts with clutter and CFAR in Day 1 Block 6 / Day 2 Block 5.

### Block 5 (13:00) — FMCW
- [x] Read manual topics **38–40** (verified here; re-read before the interview).
- [x] Work the example: 300 MHz in 80 us, slope `S = 3.75e12 Hz/s`, 12 m target → `tau = 80 ns`, beat = `S*tau = 300 kHz`. At 1.6 MS/s with 128 samples this is bin 24.
- [x] Explain how slope error scales the range axis (careful with which slope is wrong: `lab05d`).
- [x] Explain moving-target Doppler contribution and sign convention.
- [x] Contrast pulsed unambiguous range `c*PRI/2` with beat-frequency/FMCW limits.
- [x] Create and refine `lab05d_fmcw_range_doppler_ambiguity.py` in teaching/test-report style (verified here).
- [ ] Run `lab05.py` and `lab05d_fmcw_range_doppler_ambiguity.py` (verified here; run yourself with predictions first).
- [x] Explain aloud + notes (worked answers filled below; personalise with your own predictions).

#### Block 5 guide (work-through notes)
> **Refinement note (Block 5 refined):** Built topics 38–40 onto the FMCW half of `lab05.py` with a new worked demo `lab05d_fmcw_range_doppler_ambiguity.py` (beat bin 24, slope-error sign resolved, Doppler + up/down separation, velocity resolution, pulsed/FMCW ambiguity). Added given/derived numbers, Mermaid dechirp-to-ambiguity chain, boundary table (KAT-7 blank), verification meaning, worked explain-aloud answers and filled notes. Runs verified by us with `.venv/bin/python`; re-run yourself with a prediction first, as in Blocks 1–4.
**Goal:** understand FMCW ranging as "delay becomes beat frequency", then see where Doppler, coherent time and sampling ambiguity enter.

**Connection to Block 4:** Block 4's `lab05.py` Part B already mixed a delayed chirp down to a `200 kHz` beat and recovered `15 m`. Block 5 generalises that single beat into a full range–Doppler measurement: fast-time FFT for beat/range, slow-time FFT for Doppler/velocity, and explicit sampling limits. The same "same range, different limitations" discipline from Block 4 applies (slope linearity, Doppler coupling, ambiguity).

**Running scenario / given numbers (topics 15, 38–40; START-HERE.md Day 1 Block 5)**
- `c = 3e8 m/s`; sweep `B = 300 MHz` in `T = 80 us` → `S = B/T = 3.75e12 Hz/s`; stationary reflector `R = 12 m` → `tau = 80 ns`, `fb = 300 kHz`.
- Beat sampling `fs = 1.6 MS/s`, `N = 128` → bin spacing `12.5 kHz`, peak in bin `k = 24`; range bin `c/(2S) * fs/N = 0.500 m`; max beat frequency `fs/2 = 800 kHz` → max unaliased range `32 m`.
- Doppler parts: `lambda = 5 mm` (`60 GHz`), `v = 1 m/s` → `fD = 2v/lambda = 400 Hz`; coherent dwell `64 chirps × 150 us = 9.6 ms` (same as `practice/occupancy.py`) → Doppler bin `104.17 Hz`, velocity bin `0.2604 m/s`.
- Ambiguity: Doppler sampled at `1 kHz` → `+600 Hz` aliases to `-400 Hz`; pulsed `PRI = 100 us` → `c*PRI/2 = 15 km`.

**Read (15 min) — topics 38–40 (narrative, with verification meaning)**

**38 — Range–Doppler processing (two axes, two physical meanings)**
- Plain meaning: within each sweep/chirp (fast time), delay appears as a beat frequency; across coherent repetitions (slow time), radial motion appears as a phase progression. Two FFTs give a `[velocity, range]` map.
- Worked example: `256` fast samples, `64` sweeps spaced `100 us` → slow-time sample rate `10 kHz`, Doppler spacing `10000/64 = 156.25 Hz`; bin `+4` = `+625 Hz` = `+1.5625 m/s` at `lambda = 5 mm`.
- Trap: axes can be swapped in code and still produce a plausible-looking map with wrong units; shifting the wrong axis mislabels range (see `lab04b`).
- Verification meaning: inject one known tone on each axis; reversing only the slow-time phase reverses velocity while range stays fixed (`lab04b`: `+0.5208 → -0.5208 m/s`, range bin `30` unchanged).

**39 — Velocity resolution (coherent time, not sample count alone)**
- Plain meaning: for coherent monostatic narrowband measurement, nominal velocity separation `delta_v = lambda/(2*T_coh)`, so doubling observation time halves the velocity bin spacing.
- Worked example: `lambda = 5 mm`, `T = 25 ms` → `0.005/(2*0.025) = 0.10 m/s`; `50 ms` → `0.05 m/s`; our `9.6 ms` dwell → `0.2604 m/s`.
- Limits: acceleration, range migration across cells and latency constrain how long you can coherently integrate; tapering broadens peaks even if bin spacing is unchanged.
- Verification meaning: compare constant-speed and accelerating simulations at both durations; measure peak width as well as bin spacing.

**40 — Range and Doppler ambiguity (sampling creates replicas)**
- Plain meaning: sampled delay and Doppler observations repeat periodically; different physical targets can produce identical samples. The ambiguity function also describes matched-filter response versus delay/Doppler offset.
- Worked examples: identical pulses `100 us` apart → delays differing by `100 us` map to ranges `15 km` apart; Doppler sampled at `1 kHz` (`1 ms` between observations) makes `+600 Hz` appear at `-400 Hz`, i.e. at `lambda = 5 mm` a true `+1.5 m/s` appears as `-1 m/s`. For FMCW, beat frequencies above `fs/2` alias and negative ranges are folded.
- Verification meaning: inject a known delayed/Doppler-shifted copy and check for competing peaks; distinguish repetition aliases from waveform sidelobes by changing PRI or sweep slope.

**Derive (15 min) — FMCW worked example (answers included; corrected slope-error sign)**
- [x] `S = B/T = 300e6 / 80e-6 = 3.75e12 Hz/s`.
- [x] `tau = 2R/c = 2*12 / 3e8 = 80 ns`; `fb = S*tau = 3.75e12 * 80e-9 = 300 kHz`; `k = fb*N/fs = 300e3*128/1.6e6 = 24`; range bin `0.500 m`; max beat range `32 m`.
- [x] Slope sensitivity — state **which** slope is wrong: `R_est = c*fb/(2*S_est)` with `fb = S_actual*tau` gives `R_est = R_true * (S_actual/S_est)`. So if the physical sweep is 1% steeper than the nominal slope used in the estimator, range is **1% high** (`12 → 12.12 m`, `+0.12 m`); if the estimator assumes a slope 1% too high, range is **1% low** (`12 → 11.8812 m`, `-0.1188 m`). (The earlier draft said "S is 1% high → range 1% low" without specifying which slope; that is only the second case.)
- [x] Motion: `fD = 2v/lambda`; `v = 1 m/s` at `lambda = 5 mm` → `fD = 400 Hz`, which biases a delay-only FMCW range estimate by `c*fD/(2S) = 0.016 m`; up/down chirps `299.6/300.4 kHz` average to `300 kHz` (true `12 m`) and half-difference gives `400 Hz` (`1 m/s`).
- [x] Coherent dwell `T_coh = 9.6 ms` → `delta_v = lambda/(2*T_coh) = 0.2604 m/s`; topic 39's `25/50 ms` → `0.10/0.05 m/s`.

**FMCW dechirp → range–Doppler → ambiguity chain (UML-style Mermaid)**

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef proc fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef data fill:#e6f4ea,stroke:#137333,color:#111;
    classDef risk fill:#fce8e6,stroke:#c5221f,color:#111;

    TX["«source»<br/>Linear chirp<br/>B = 300 MHz, T = 80 us<br/>S = B/T = 3.75e12 Hz/s"]:::src
    REF["«source»<br/>Reference sweep<br/>f0 + S*t"]:::src
    TGT["«flow»<br/>Reflector + motion<br/>R = 12 m, tau = 80 ns<br/>v = 1 m/s -> fD = 400 Hz"]:::src
    MIX[["«process»<br/>Dechirp / mix<br/>fb = S*tau +/- fD<br/>sign set by mixer"]]:::proc
    FAST[["«process»<br/>Fast-time FFT (N=128)<br/>bin 12.5 kHz -> 0.5 m"]]:::proc
    SLOW[["«process»<br/>Slow-time FFT (T_coh=9.6 ms)<br/>bin 104.17 Hz -> 0.2604 m/s"]]:::proc
    MAP[/"«data»<br/>Range-Doppler map<br/>power [velocity, range]"/]:::data
    AMB["«risk»<br/>Ambiguity<br/>fb > fs/2; PRI aliasing<br/>+600 Hz @1 kHz -> -400 Hz"]:::risk

    TX -->|"RF sweep, Hz"| TGT
    TGT -->|"delayed sweep f0+S(t-tau), V"| MIX
    REF -->|"f0+S*t, V"| MIX
    MIX -->|"beat tone 300 kHz, V"| FAST
    FAST -->|"range bin 24 -> 12.000 m"| MAP
    FAST -->|"phase across chirps"| SLOW
    SLOW -->|"velocity bin, m/s"| MAP
    AMB -.->|"wrong slope / PRI / dwell"| MAP
```

**FMCW-to-ambiguity boundary table (KAT-7 column intentionally blank)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| Chirp generator | `B`, `T`, slope `S = B/T`, sweep linearity, start phase | Hz, us, Hz/s, rad |  |
| TX/RX mixer / dechirp | beat frequency `fb`, mixer sign convention, image/leakage, IF bandwidth | Hz, dBc, MHz |  |
| Fast-time ADC / FFT | `fs`, `N`, bin spacing, range bin `c*fs/(2*S*N)`, max beat range `c*fs/(4*S)` | MS/s, Hz, m |  |
| Slow-time / chirp timing | PRI/chirp interval, `T_coh`, Doppler bin `1/T_coh`, velocity bin `lambda/(2*T_coh)` | us, ms, Hz, m/s |  |
| Doppler / motion | `fD = 2v/lambda`, up/down beat pair, sign of radial speed | Hz, m/s |  |
| Ambiguity / validation | pulsed `R_unamb = c*PRI/2`, Doppler alias limits `±fs_low/2`, slope-error scale | m, Hz, % |  |

Notes: `fb = S*tau` is exact only for a linear chirp and a stationary reflector; moving targets add `fD` with sign set by the mixer convention. Slope calibration scales the entire range axis, so verify it with a known fixed delay. KAT-7 entries stay blank until Block 7.

**Experiment (20 min) — `lab05.py` Part B + `lab05d_fmcw_range_doppler_ambiguity.py`**
- `lab05.py` Part B (anchor): `S_fmcw = 2e12`, `fb_fs = 1e6`, `K = 50`, `beat = np.exp(2j*np.pi*200e3*np.arange(K)/fb_fs)`; `np.fft.fftfreq(K, 1/fb_fs)[abs(np.fft.fft(beat)).argmax()]` returns `200000 Hz`; `tau = f/S = 100 ns`, `R = c*f/(2*S) = 15.000 m` (bin spacing `20 kHz` → `1.50 m` range bin).
- `lab05d_fmcw_range_doppler_ambiguity.py` (new worked demo) prints and checks all four parts with explicit `TEST A/B/C/D PASS` and a compact guard:
  - Part A: `S = 3.75e12`, `tau = 80 ns`, `fb = 300 kHz`, FFT peak bin `24`, `R = 12.000 m`, range bin `0.500 m`, max beat range `32.0 m`.
  - Part B: slope error `±1%` → `R = 12.1200 m` (physical slope high) or `11.8812 m` (assumed slope high).
  - Part C: `fD = 400 Hz` → `0.016 m` bias; up/down beats `299.6/300.4 kHz` recover `12.000 m` and `1.000 m/s`; `delta_v = 0.2604 m/s` at `9.6 ms`, `0.10/0.05 m/s` at `25/50 ms`.
  - Part D: `+600 Hz` sampled at `1 kHz` → `-400 Hz` (`+1.50 → -1.00 m/s`); pulsed `PRI = 100 us` → `15 km`, `PRI = 150 us` → `22.5 km`.

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why does a stationary delayed chirp produce a constant beat tone?**
  - TX instantaneous frequency is `f_TX(t) = f0 + S*t`; an echo delayed by `tau` has `f_RX(t) = f0 + S*(t - tau)`. Mixing (multiplying complex exponentials and low-pass filtering) leaves the difference frequency `f_TX - f_RX = S*tau`, independent of `t`: a constant tone. Since `tau = 2R/c`, `R = c*fb/(2S)` (topic 15, `lab05.py`: `200 kHz` at `S = 2e12` → `100 ns` → `15 m`; `lab05d`: `300 kHz` at `S = 3.75e12` → `80 ns` → `12 m`). The sign of the beat depends on which term you subtract and whether the chirp is up or down, so verify it against a known delay before assigning signed velocity.
  - What breaks this: a non-linear sweep (`S` not constant) smears the beat; a moving target adds Doppler `fD = 2v/lambda`; finite IF/ADC bandwidth or `fb > fs/2` aliases the beat.

- [x] **How does slope error scale the range axis?**
  - `R_est = c*fb_obs/(2*S_est)` and `fb_obs = S_actual * tau = S_actual * 2R_true/c`, so `R_est/R_true = S_actual/S_est`: the range axis scales directly with the ratio of actual to assumed slope. A 1% slope error gives ~1% range error, which is `0.12 m` at `12 m` (`lab05d` Part B) — comparable to Block 4's `~1 m` resolution only at much larger ranges or smaller `B`, but far larger than sub-bin peak interpolation precision.
  - Sign discipline: physical sweep 1% steeper than nominal → range **overestimated** (`12.12 m`); estimator slope 1% too high for a nominal sweep → range **underestimated** (`11.8812 m`). Verify slope by injecting a known fixed delay and checking the beat frequency; in hardware also check temperature drift and DAC/LO linearity.

- [x] **What does a moving target add, and why does sign convention matter?**
  - Radial motion adds `fD = 2v/lambda` to the beat (`v = 1 m/s` at `lambda = 5 mm` → `400 Hz`), so a delay-only estimate is biased by `c*fD/(2S)` (`0.016 m` in `lab05d`, `0.15 m` in `lab05c` where `S` is lower). Up/down (or alternating) chirps give `f_up = S*tau - fD`, `f_down = S*tau + fD` (for one convention): their average removes Doppler (`300 kHz` → `12 m`) and their half-difference gives `fD` (`400 Hz` → `1 m/s`).
  - Sign matters because reversing the mixer inputs or the chirp direction flips the sign of both beat and Doppler; without checking a cart moving in a known direction you can report approaching as receding, and the up/down averaging can be applied with the wrong sign. `lab04b` shows the equivalent check on the 2D map: reversing slow-time phase sign flips velocity from `+0.5208` to `-0.5208 m/s` while range stays at bin `30`.

- [x] **Contrast pulsed unambiguous range `c*PRI/2` with FMCW beat-frequency limits.**
  - Pulsed radar transmits every `PRI` and waits for echoes; an echo delayed by more than `PRI` is indistinguishable from one in the next pulse, so `R_unamb = c*PRI/2` (`PRI = 100 us` → `15 km`; `150 us` → `22.5 km`, `lab05d`). Short PRI improves unambiguous range but limits duty cycle/average power; long PRI improves energy but invites range ambiguity.
  - FMCW has no TX blanking (good for short range) but its beat must stay inside the IF/ADC band: `0 <= fb < fs/2` gives `R_max = c*fs/(4*S)` (`32 m` at `fs = 1.6 MS/s`, `S = 3.75e12 Hz/s`; `~1.49 m` for `99` usable positive bins of `practice/occupancy.py` with `S = 1e13 Hz/s`). Slow-time sampling also limits unambiguous Doppler to `±1/(2*PRI)` (`±3.33 kHz` at `PRI = 150 us`, `±0.5 kHz` at `1 ms`, where `+600 Hz` aliases to `-400 Hz`). Both families also have waveform sidelobes that are *not* ambiguity replicas; distinguish them by changing PRI or chirp slope.

**Block 5 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: `B = 300 MHz / 80 us` → `S = 3.75e12 Hz/s`; `12 m` → `tau = 80 ns` → `fb = 300 kHz` → bin `24` at `1.6 MS/s, 128` samples, range bin `0.5 m`; a 1% slope error should scale range by ~1% (sign depending on which slope is wrong); `v = 1 m/s` at `5 mm` → `400 Hz`, up/down should remove the `0.016 m` bias; doubling `T_coh` should halve `delta_v`; `+600 Hz` at `1 kHz` Doppler sampling should alias to `-400 Hz`.
- Observation: `.venv/bin/python lab05d_fmcw_range_doppler_ambiguity.py` → bin `24`, `R = 12.000 m`, range bin `0.500 m`, max beat range `32.0 m`; slope cases `12.1200 m` / `11.8812 m`; `fD = 400 Hz`, bias `0.016 m`, up/down `299.6/300.4 kHz` → `12.000 m` & `1.000 m/s`; `delta_v = 0.2604 m/s` (`9.6 ms`), `0.10/0.05 m/s` (`25/50 ms`); `+600 → -400 Hz` (`+1.50 → -1.00 m/s`); pulsed `PRI = 100/150 us` → `15/22.5 km`. `lab05.py` Part B still gives `200 kHz → 15.000 m`; all `TEST ... PASS` and combined guards passed.
- Explanation: delay becomes a constant beat frequency `S*tau` for a linear chirp and a stationary target, so FMCW converts range estimation into frequency estimation; slope error multiplies the whole range axis, motion adds `fD = 2v/lambda`, coherent time sets velocity spacing, and finite fast-/slow-time sampling sets unambiguous range/Doppler.
- Uncertainty: actual KAT-7 (or real radar) chirp slope/linearity, sweep bandwidth, beat sample rate and FFT length, PRI/chirp interval, IF filtering and mixer sign convention (KAT-7 column stays blank until Block 7); whether the real system uses up/down chirps or multi-sweep Doppler processing; how range migration and acceleration are handled over longer dwells; how beat-frequency ambiguity is resolved in the scene; and how these limits feed into the range–Doppler windowing and DC-removal choices of Block 6.

### Block 6 (14:00) — DSP / data cube / FFT / clutter
- [x] Read manual topics **28–32** (verified here; re-read before the interview).
- [x] Refine `lab04.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab04.py` (verified here; run yourself with a prediction first).
- [x] Create and refine `lab04a_fft_leakage_window.py` and `lab04b_axes_and_shift.py` in the same style.
- [ ] Run both companion demos (verified here).
- [x] Refine `practice/compare.py` into teaching/test-report style (docstring, comments, human-readable output, explicit `TEST ... PASS`, compact guard).
- [ ] Run: `.venv/bin/python practice/compare.py` (verified here).
- [x] Inspect `range_doppler` in `practice/occupancy.py` (axes, Hann window, `fftshift` on axis 0, positive beat bins).
- [x] Predict which axis needs shifting before running/confirming (slow-time/Doppler axis 0).
- [x] Explain why a Hann window reduces leakage but broadens the main lobe (`lab04a`).
- [x] Compare before/after subtracting slow-time mean (DC removal) (`practice/compare.py`, `lab04b`).
- [x] Explain why a stationary person can disappear together with stationary clutter.
- [x] Practice rule: report the **strongest cell**, never infer occupancy from that alone.
- [x] Explain aloud + notes (worked answers filled below; personalise with your own predictions).

#### Block 6 guide (work-through notes)
> **Refinement note (Block 6 refined):** Refactored `lab04.py` and `practice/compare.py` into teaching/test-report style and added `lab04a_fft_leakage_window.py` (7 vs 7.4 cycles, Hann window, zero-padding) and `lab04b_axes_and_shift.py` (cube axes, `fftshift` direction, slow-time DC removal). Built topics 28–32 into one narrative with given/derived numbers from `practice/occupancy.py`, Mermaid data-cube-to-decision flow, boundary table (KAT-7 blank), line-by-line lab meanings, worked explain-aloud answers and filled notes. Runs verified by us with `.venv/bin/python`; re-run yourself with a prediction first, as in Blocks 1–5.
**Goal:** make FFT/cube axes concrete; see how processing choices (windowing, DC removal, axis shifts) change what you can and cannot conclude from a range–Doppler map.

**Connection to Blocks 4–5:** Blocks 4–5 built one delay/beat estimate at a time. Block 6 arranges many sweeps and receivers into a **data cube** and turns it into a 2D `[velocity, range]` power map. Every processing step now has a physical meaning and a trap: the axis you FFT decides whether you get metres or m/s; the window trades sidelobes against main-lobe width; zero-padding only interpolates; subtracting slow-time DC removes static walls *and* stationary people; and there is always a strongest noise cell.

**Running scenario / given numbers (`lab04.py`; `practice/occupancy.py` RadarConfig; topics 28–32)**
- `lab04.py`: raw `[receiver=3, sweep=8, fast_time=64]` → transposed `[fast_time=64, receiver=3, sweep=8]`; unit complex tone `exp(2j*pi*7*n/64)` (exactly 7 cycles in 64 samples) → FFT bin `7`, amplitude `1.0` on all 24 (receiver, sweep) vectors.
- `practice/occupancy.py`: `c = 299_792_458 m/s`, `f0 = 60 GHz` (`lambda = 5 mm`), `B = 1 GHz`, `fs = 2 MS/s`, `200` fast samples → `T_chirp = 100 us`, `S = 1e13 Hz/s`; `64` chirps, `PRI = 150 us` → `T_coh = 9.6 ms`; Hann window on both axes; `fftshift` on axis 0 only; positive beat bins `0..99`.
  - Fast-time bin `fs/200 = 10 kHz` → range bin `c/(2S)*10 kHz = 0.149896 m`; usable range up to `~14.84 m`.
  - Slow-time bin `1/9.6 ms = 104.167 Hz` → velocity bin `lambda/(2*T_coh) = 0.260417 m/s`; unambiguous `±3.333 kHz` = `±8.33 m/s`.
- RFI arithmetic (topic 31–32): interferer in `12/200` frames = `6.0%` of frames; if only `1/8` equal bands, `12/1600 = 0.75%` of time–band cells; keeping `80/100` coherent observations costs `10log10(80/100) = -0.97 dB` SNR after perfect interference removal.

**Read (15 min) — topics 28–32 (narrative, with verification meaning)**

**28 — DSP (preserve raw data; know what averaging assumes)**
- Plain meaning: operations on sampled signals — windowing, FFTs, averaging, filtering — each with assumptions about coherence, stationarity and noise.
- Worked example / consequence: coherent averaging requires phase stability; non-coherent power averaging loses phase but tolerates it. Subtracting slow-time mean assumes static contributions are constant across the dwell.
- Verification meaning: keep raw complex samples so any processing choice (window, DC removal, mask) can be replayed; compare processed and unprocessed maps on the same scene (`practice/compare.py`).

**29 — FFT (bin spacing, leakage, zero-padding)**
- Plain meaning: an `N`-point FFT maps `N` time samples to bins spaced `fs/N`; a tone with an integer number of cycles lands in one bin, otherwise energy leaks into neighbours.
- Worked examples: `1 MHz` sampling, `1000` samples → `1 kHz` bins; `8 kHz`, `16` samples → `500 Hz` bins, so a `1.5 kHz` complex tone lands in bin `3`; padding to `64` moves it to bin `12` (interpolation, not improved resolution). In `lab04a`, `7.4` cycles in `64` samples has `-16.24 dBc` rectangular sidelobes in the unpadded 64-point FFT (peak amplitude drops to `0.7569`); Hann lowers sidelobes to `-32.27 dBc` (padded envelope: `-17.80 → -31.46 dBc`) but widens the −3 dB lobe `0.875 → 1.500` bins and costs `1.83 dB` white-noise SNR.
- Verification meaning: keep the record fixed and vary padding (interpolation only), then lengthen the record and compare two close tones (real resolution improves).

**30 — Channelisation (filter before decimation; check ordering)**
- Plain meaning: split a wide band into narrower filtered streams at lower sample rates.
- Worked example: 8-band critically sampled complex filter bank fed at `8 MHz` → eight `1 MHz` streams; a tone at `2.1 MHz` lies `0.1 MHz` above the `2 MHz` channel centre in an unshifted uniform bank.
- Trap: decimating without filtering aliases other bands into the selected stream; filters have group delay that matters when comparing phase across channels.
- Verification meaning: sweep a tone across a band edge and record adjacent-channel leakage plus compensated delay.

**31 — RFI processing (characterise time/frequency occupancy)**
- Plain meaning: detect and describe unwanted external emitters so they can be flagged rather than mistaken for radar returns.
- Worked example: `12` of `200` frames contaminated = `6%` whole-frame rejection; `12` of `200*8 = 1600` time–band cells = `0.75%` if confined to one of eight bands.
- Verification meaning: compare flagged bins against a controlled on/off record and confirm moving echoes are retained.

**32 — Interference mitigation (exclusion has a cost)**
- Plain meaning: blank, notch or exclude contaminated samples/bands before correlation, while tracking the discarded fraction and its effect on the desired echo.
- Worked example: keeping `80/100` equal coherent observations costs `10log10(80/100) = -0.97 dB` relative SNR even with perfect interference removal; gaps also change the effective spectral window and can raise sidelobes.
- Verification meaning: apply the same mask to a clean tone and compare peak level and largest off-peak response with the unmasked case.

**Data cube → decision flow (UML-style Mermaid)**

```mermaid
flowchart LR
    classDef src fill:#e8f0fe,stroke:#1a73e8,color:#111;
    classDef proc fill:#f3e8fd,stroke:#9334e6,color:#111;
    classDef data fill:#e6f4ea,stroke:#137333,color:#111;
    classDef risk fill:#fce8e6,stroke:#c5221f,color:#111;

    RAW[/"«data»<br/>Raw complex cube<br/>[rx, sweep, fast_time] or [chirp, fast]"/]:::src
    AX[["«process»<br/>Axis order + transpose<br/>decide FFT axis by units"]]:::proc
    DC[["«process»<br/>Slow-time mean removal<br/>static clutter AND stationary person lost"]]:::proc
    WIN[["«process»<br/>Hann window (7.4 cycles)<br/>64-pt sidelobes -16.2 -> -32.3 dBc<br/>padded lobe 0.875 -> 1.500 bin, -1.83 dB SNR"]]:::proc
    FFT[["«process»<br/>FFT fast (beat/range) + FFT slow<br/>(Doppler/velocity); fftshift axis 0 only"]]:::proc
    MAP[/"«data»<br/>Power map [velocity, range]<br/>range bin 0.1499 m, vel bin 0.2604 m/s"/]:::data
    PEAK{{"«decision»<br/>Strongest cell?<br/>abs power, local background, persistence"}}:::proc
    RFI["«risk»<br/>RFI / gaps / masking<br/>12/200 frames = 6%; 80/100 -> -0.97 dB"]:::risk
    NPEAK["«risk»<br/>Noise peak<br/>clutter DC True: 0.0013, ~11 dB/median"]:::risk

    RAW --> AX --> DC --> WIN --> FFT --> MAP --> PEAK
    RFI -.->|"blank / notch before correlation"| AX
    PEAK -->|"consistent mover above background"| MAP
    PEAK -->|"no persistence / noise-level peak"| NPEAK
```

**Cube-to-inference boundary table (KAT-7 column intentionally blank)**

| Boundary / block | Observable (what you could measure) | Units | KAT-7: personally accessed? (honest) |
|---|---|---|---|
| Raw ADC / cube | axis order `[rx, chirp, fast]`, sample rate, complex I/Q, full scale | samples, MS/s, counts |  |
| Slow-time / DC | chirps per dwell, PRI, `T_coh`, slow-time mean, removed static power | chirps, us, ms, dB |  |
| Window / taper | Hann vs rectangular, sidelobe level, −3 dB width, coherent-gain SNR loss | dBc, bins, dB |  |
| Fast-time FFT | `N`, bin spacing, peak bin, range bin, zero-padding factor | bins, Hz, m |  |
| Slow-time FFT | Doppler bin, `fftshift` axis, velocity bin, sign of phase ramp | Hz, m/s, rad |  |
| RFI / mitigation | contaminated frame/band fraction, masked cells, SNR cost, sidelobe rise | %, dB, dBc |  |
| Peak / decision | strongest cell (range, velocity, power), local median, peak/median dB, persistence | m, m/s, W/arb, dB, frames |  |

Notes: shifting the wrong axis produces a plausible map with wrong physical labels; zero-padding interpolates without adding resolution; a stationary person has the same slow-time signature as static clutter. KAT-7 entries stay blank until Block 7.

**Experiment A — `lab04.py` (line-by-line meaning) + `lab04a_fft_leakage_window.py`**
- `n = np.arange(64)`, `raw = np.ones((3, 8, 1)) * np.exp(2j*np.pi*7*n/64)`: `(64,)` tone broadcast against `(3, 8, 1)` → shape `(3, 8, 64)` = `[receiver, sweep, fast_time]`; exactly 7 integer cycles over 64 samples.
- `cube = raw.transpose(2, 0, 1)` → `(64, 3, 8)` = `[fast_time, receiver, sweep]`; `spec = np.fft.fft(cube, axis=0)/64` transforms each of 24 vectors along fast time; dividing by 64 normalises the exact-bin complex tone to amplitude `1.0`.
- Report prints `Shape (64, 3, 8) Peak indices [7]`, `Peak amplitude 1.000`, plus `TEST A/B/C PASS` and compact guard `assert cube.shape == (64,3,8) and np.allclose(spec[7], 1)`.
- **Change one thing (`lab04a`)**: replace `7` with `7.4`. On the same unpadded 64-point rectangular FFT the peak drops to `0.7569` (scalloping ~2.4 dB) and sidelobes rise to `-16.24 dBc`; with Hann the peak is `0.9039` and sidelobes `-32.27 dBc` (width `2` vs `1` bin). On the 16× padded envelope the true peak is at `7.375` bins with rectangular `-17.80 dBc` / width `0.875` bin vs Hann `-31.46 dBc` (`-13.7 dB` lower) / width `1.500` bin (`1.71×` wider); Hann's white-noise SNR loss is `10log10(sum(w)^2/(N*sum(w^2))) = -1.83 dB`. Padding only interpolates (`7.0 → 7.375`), it does not lengthen the 64-sample observation.

**Experiment B — `practice/occupancy.py`, `practice/compare.py`, `lab04b_axes_and_shift.py`**
- `occupancy.simulate()` returns complex `[chirp, fast-time]`; `range_doppler()` applies Hann on both axes, `np.fft.fft2`, `fftshift(..., axes=0)` (Doppler only), keeps `power[:, :samples//2]` (non-negative beat bins), and maps beat to range via `ranges = c*beat/(2*S)` and slow-time frequency to velocity via `velocity = fftshift(fftfreq(chirps, d=PRI))*lambda/2`.
- Prediction: **axis 0 (slow time / Doppler)** needs shifting because Doppler is bipolar around zero; fast-time beat bins are already non-negative, so shifting axis 1 would misplace the range peak (`lab04b` TEST C: peak moves from fast bin `30` to `99`). Reversing slow-time phase sign flips velocity `+0.5208 → -0.5208 m/s` while range stays at bin `30` (`4.4969 m`, `lab04b` TEST B).
- `practice/compare.py` (seeded `1`) report — final numbers verified:
  - `walking, no DC`: `2.0985 m, +1.3012 m/s, power 0.5203` (`57.21 dB` over median)
  - `walking, DC removed`: `2.0985 m, +1.3012 m/s, power 0.5203` (`57.34 dB` over median; mover survives)
  - `clutter, no DC`: `1.1992 m, 0.0000 m/s, power 0.5054` (static clutter dominates)
  - `clutter, DC removed`: `9.8932 m, -5.2047 m/s, power 0.0013` (`10.98 dB` over median — a noise peak, not a person)
- `lab04b` DC-removal mechanism on a controlled `static 0.8 + mover 1.0` tone: static cell power `0.648804 → 3.036e-05` (`-43.30 dB`), moving peak `1.008793 → 1.000000` (`-0.04 dB`).

**Explain aloud (10 min) — worked answers (say them without notes, then compare)**

- [x] **Why does a Hann window reduce leakage but broaden the main lobe?**
  - A finite `N`-sample record is implicitly multiplied by a rectangular window, whose spectrum has slowly decaying sidelobes (`~1/f`), so a tone at a fractional bin (`7.4` cycles) spreads energy across many bins (`-16.24 dBc` beyond ±2 bins in the 64-point `lab04a` FFT; `-17.80 dBc` on the 16× padded envelope). A Hann window tapers samples smoothly to zero at both edges, reducing the discontinuity and thus sidelobes to `-32.27 dBc` (`-16.0 dB` better; `-31.46 dBc` / `-13.7 dB` better padded).
  - The cost is Fourier uncertainty: tapering reduces the effective coherent aperture length, so the main lobe widens (`1 → 2` bins unpadded; `0.875 → 1.500` bins, `1.71×`, padded in `lab04a`), and the non-uniform weights lose coherent gain (`sum(w) = 31.5` vs `64`), giving `10log10(sum(w)^2/(N*sum(w^2))) = -1.83 dB` white-noise SNR loss. Rule of thumb: use rectangular (or light taper) to separate close equal targets; taper when a strong neighbour's sidelobes could hide a weak one. Zero-padding changes only the display grid, never either of these physical trade-offs.

- [x] **Why can subtracting the slow-time mean remove a stationary person as well as clutter?**
  - Slow-time mean subtraction computes `x - mean(x, axis=0)` across chirps at each fast-time bin. Any scatterer with constant complex amplitude over the dwell — a wall, a desk, *or a person standing still* — has zero slow-time Doppler frequency (`0 Hz`), so it lives in that mean and is subtracted along with the clutter. In `lab04b` the static return drops `-43.30 dB`; in `practice/compare.py` the `1.1992 m, 0 m/s, 0.5054` clutter peak vanishes.
  - A moving target has a phase ramp across chirps, so its mean is small and it survives (`+1.3012 m/s` peak unchanged at `0.5203` in `compare.py`; `-0.04 dB` change in `lab04b`). Mitigation options: MTI/notch filters that explicitly trade minimum detectable velocity for clutter rejection, or tracking/coherent change detection that preserves stationary targets by comparing across dwells. Always keep raw data to replay the choice.

- [x] **Why is "strongest cell" not the same as "target present"?**
  - There is always a largest value in a noise-only map. In `practice/compare.py`, after DC removal of the clutter scene the strongest cell is `9.8932 m, -5.2047 m/s, power 0.0013` — roughly `400×` lower than the real mover's `0.5203` and only `10.98 dB` above the map median (`57.34 dB` for the walking mover). Reporting just the cell coordinates would claim a person in an empty room.
  - A defensible report gives: absolute peak power vs noise floor / local median, peak-to-background ratio, cell shape/width consistent with the window, persistence across frames, and physical plausibility. RFI or clipping can also create strong cells or raised sidelobes (`12/200` frames = `6%`; blanking `20` of `100` coherent samples costs `-0.97 dB` and raises sidelobes, topics 31–32). Therefore `features()` in `occupancy.py` deliberately returns `log_energy`, `log_peak_ratio`, `moving_fraction`, `range_centroid_m` and `velocity_rms_m_s` rather than only the peak coordinates, and the course rule is: **report the strongest cell plus context; never infer occupancy from that alone.**

**Block 6 notes (our worked run — personalise with your own predictions before the interview)**
- Prediction: `lab04.py` should give `(64,3,8)` and bin `7` at amplitude `1.0`; changing `7 → 7.4` should leak into neighbouring bins; Hann should lower sidelobes but widen the main lobe and cost ~1.8 dB; in `occupancy.py` only the Doppler axis (0) needs `fftshift`; DC removal should preserve the walking mover but erase the static clutter peak, leaving only a weak noise maximum.
- Observation: `lab04.py` → `Shape (64, 3, 8) Peak indices [7]`, `Peak amplitude 1.000`. `lab04a` → `7.4` cycles 64-point rect peak `0.7569`, sidelobes `-16.24 dBc`, width `1` bin; Hann peak `0.9039`, sidelobes `-32.27 dBc`, width `2` bins; 16× padded peak `7.375` with rect `-17.80 dBc` / `0.875` bin vs Hann `-31.46 dBc` / `1.500` bin, SNR loss `-1.83 dB`. `lab04b` → range bin `0.1499 m`, velocity bin `0.2604 m/s`, `+208.33 Hz` → velocity index `34` (`+0.5208 m/s`), phase reversal → index `30` (`-0.5208 m/s`), wrong shift axis `1` → fast bin `99`; static `-43.30 dB`, moving `-0.04 dB`. `practice/compare.py` → walking `2.0985 m / +1.3012 m/s / 0.5203` both DC settings; clutter `1.1992 m / 0 m/s / 0.5054` → `9.8932 m / -5.2047 m/s / 0.0013` (`10.98 dB`/median). All `TEST ... PASS` and combined guards passed.
- Explanation: axes and bin widths follow directly from the FFT axis and record length; tapering trades sidelobes for main-lobe width and SNR; padding interpolates; slow-time mean subtraction is a high-pass filter in Doppler that cannot distinguish a still person from static clutter; and a noise-only map always has a maximum, so detection needs absolute power, local background and persistence.
- Uncertainty: actual KAT-7 (or real sensor) cube axes, sample rates, dwell length, window/taper, MTI/DC-removal policy and detection thresholds (KAT-7 column stays blank until Block 7); whether the real system reports a strongest cell or a tracked detection with persistence; how RFI blanks/notches are chosen and logged; how range–Doppler coupling and range migration appear in real moving scenes; and how these DSP choices connect to CFAR and multi-target tracking in Day 2.

### Block 7 (15:15) — Personal evidence (time-boxed)
- [ ] Spend up to **20 min** checking your existing project locally for runnable entry points, plots, and tests.
- [ ] If GNU Radio is installed, trace one existing flowgraph and note sample rate, delay units, expected output. Otherwise use `lab05.py` as the concrete example.
- [ ] Spend remaining time preparing your **KAT-7 evidence sheet** (use template at the bottom of this file). Keep personal work separate from repo examples.
- [x] Fill the evidence-sheet structure and a truthful supplied-exercise example (`lab05.py`, clearly labelled as a supplied exercise, NOT KAT-7) — see guide.
- [ ] **Your turn (do not skip / do not invent):** fill the KAT-7 and SKA-Low sheets with your own real measurements, numbers and scope; KAT-7 evidence column in boundary tables stays blank until you do.
- [ ] Do not invent a fault or claim ownership of the complete architecture.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 7 guide (work-through notes)
> **Refinement note (Block 7 refined):** Turned the time-boxed personal-evidence block into an interview-safe worksheet: strict 20/40 min split, a 10-field evidence sheet linked to the bottom-of-file template, a worked *supplied-exercise* example (`lab05.py`, explicitly not KAT-7), a 90-second story scaffold, and guardrails against invented faults or ownership. All KAT-7 evidence columns and personal fields remain intentionally blank for you to fill from real experience. No KAT-7 numbers were invented by us.
**Goal:** convert your own real experience into interview-safe evidence. Be concrete, scoped, and honest.

**Why this block is different:** Blocks 1–6 are supplied simulations where we can compute and verify every number. Block 7 is about **your** work; nothing here may be fabricated. The purpose is to make it effortless to say: *what I personally did, what I injected, what I predicted with units, what I observed, what else could explain it, which measurement decided between explanations, and what the test did NOT prove.*

**Time box (strict)**
- **20 min** — inspect your own local project evidence: runnable entry points, plots, test scripts, logs, and (if GNU Radio is installed) one flowgraph: note sample rate, delay units and expected output. Write down file paths and commands, not vague recollections.
- **40 min** — fill the KAT-7 evidence sheet (template at the bottom of this file); start the SKA-Low sheet only if time permits. Use actual numbers from your notes/instruments; leave unknown fields blank rather than guessing.

**Evidence-sheet field guide (10 fields, with what each must answer)**

| Field | Question it answers | Interview-safe phrasing |
|---|---|---|
| System purpose | What was being verified, at which subsystem? | "We verified the correlator's frequency response / lag mapping …" |
| Personal scope | What did *you* personally run, change, measure or decide? | "I configured the generators, captured spectra and compared …" (not "the team built …") |
| Input stimulus / requirement | What was injected, at what amplitude/frequency/timing, and what spec applied? | "Two tones at … dBm; expected lag resolution … ns" |
| Predicted result + units | What did you expect *before* observing, with units? | "Peak at bin 24 = 300 kHz → 12.0 m" |
| Observation | What did the instrument/output actually show, with units? | "Spectrum analyser showed …; measured delay … ns" |
| Alternative explanation | What else could produce the same symptom? | "Cable delay, gain error, AGC, source spur …" |
| Deciding measurement | What single check discriminates between explanations? | "Swap cables / inject known delay / sweep level …" |
| Action | What did you do based on that measurement? | "Recalibrated the delay offset and re-ran …" |
| Actual outcome | What changed afterwards, quantitatively? | "Residual fell from … to … ns" |
| Limitation | What did this test NOT prove? | "Did not validate temperature drift or full channel count …" |

**Worked example of the *structure* (SUPPLIED EXERCISE `lab05.py` — NOT KAT-7, NOT personal work)**
Use this only to see the shape of a complete, honest entry; do **not** present it as your KAT-7 evidence.
- System purpose: demonstrate two ways to estimate the range of a stationary reflector from a known delay.
- Personal scope (in this repo): ran `.venv/bin/python lab05.py` and derived `tau = 2R/c`; no hardware accessed.
- Input stimulus / requirement: `R = 15 m` → `tau = 100 ns`; pulsed `fs = 100 MHz, N = 200, S = 10e12 Hz/s`; FMCW `S = 2e12 Hz/s`, `200 kHz` beat tone, `fb_fs = 1 MHz, K = 50`.
- Predicted result + units: matched-filter lag `10` samples = `100 ns` → `15.000 m`; beat `200 kHz` → `100 ns` → `15.000 m`.
- Observation: `Ranges (m) [15. 15.]`, `TEST A/B/C PASS` and combined guard.
- Alternative explanation: a matching peak could come from an indexing offset (`len(tx)-1`) or a canned constant rather than true delay estimation.
- Deciding measurement: change the injected delay (e.g. `10 → 20` samples) and verify the lag moves by exactly `10` samples = `100 ns` = `+15 m`; swap correlation inputs to check lag-sign reversal (topic 33).
- Action: subtract `len(tx)-1` from the full-convolution peak and verify on a zero-delay copy before interpreting range.
- Actual outcome: lag `10` maps to `100 ns`, `15.000 m` on both mechanisms.
- Limitation: noise-free single stationary target; does not validate resolution (`7.50 m` vs `1.50 m` bin), Doppler bias, blanking, or any hardware behaviour.

**If no local GNU Radio evidence handy:** use `lab05.py` exactly as above *as a technical anchor for the calculation*, while keeping your KAT-7 sheet filled only with real KAT-7 work (correlator verification with signal generators and spectrum analysers). Never relabel a supplied exercise as professional experience.

**Guardrails (important)**
- Do not invent a fault, a number, or an ownership claim. If you do not remember a number, leave it blank or state the order of magnitude with explicit uncertainty.
- Separate "I observed / I ran / I changed" from "the system / the team did".
- Prefer one truthful, specific story over broad claims; a scoped, verifiable story beats an impressive-sounding vague one.
- Keep personal work and repo examples in separate files/sections (the evidence sheet at the bottom of this file is yours to fill; KAT-7 columns in the boundary tables stay blank until you fill them).

**Explain aloud (10 min) — 90-second KAT-7 story scaffold**
1. **Purpose + context (15 s):** what subsystem was being verified and why.
2. **Your scope (15 s):** what *you* personally ran/built/measured; explicitly name what was not yours.
3. **Stimulus + prediction (20 s):** what was injected and the expected result with units.
4. **Observation + discriminating check (25 s):** what happened, what else could explain it, and the measurement that decided.
5. **Outcome + limitation (15 s):** what changed, and what the test did *not* prove.

**Block 7 notes (your blanks — personalise from real evidence; we have deliberately left these empty)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 8 (16:15) — Closed-book check
- [ ] Draw the receiver in **5 minutes** (closed book) — use the Day 1 chain in the Block 1 guide to self-check afterwards.
- [ ] Answer MOCK questions **1–4** (from `MOCK.md`) without looking at key.
- [x] Create and refine `day1_closed_book_check.py` (MOCK Q1–4 reworked with different numbers + range-vs-amplitude demo).
- [ ] Rework one missed calculation with different numbers (verified examples in `day1_closed_book_check.py`).
- [ ] Finish with a 2-minute recording/explanation: why can the range peak be correct while amplitude is wrong? (worked answer below; say it aloud first).
- [ ] Score/check answers against `MOCK.md` answer key only after attempting (rubric below).

#### Block 8 guide (work-through notes)
> **Refinement note (Block 8 refined):** Turned the closed-book check into a calibrated 60-minute self-exam with a verified companion script `day1_closed_book_check.py` (MOCK Q1–4 reworked with different numbers plus the range-vs-amplitude demo), structured direct-answer / physical-law / discriminating-test answers, the 2-minute recording script, and the 0/1/2 scoring rubric from `MOCK.md`. All calculations verified with `.venv/bin/python`; your own closed-book score and recording remain for you to fill.
**Goal:** active recall + calibration. Find gaps now, not in the interview.

**Connection to Blocks 1–7:** this is the first closed-book consolidation of Day 1's full chain: timing → power → receiver → pulses → FMCW → DSP → personal evidence. Every answer should follow the same three-part shape: **direct answer → physical law/numbers → one discriminating test/check**.

**Closed-book sequence (60 min)**
1. **5 min:** draw the receiver chain from memory: antenna/RF front end → filter/LNA/mixer/LO → ADC → DSP → detector/tracker; label units where possible (self-check against Block 1's Mermaid chain and boundary table afterwards).
2. **25 min:** answer `MOCK.md` questions 1–4 **without the key**. Write the direct answer first, then the physics with one number, then one measurement that would discriminate.
3. **15 min:** pick one missed/uncertain calculation and rework it with **different numbers** (ready-made examples in `day1_closed_book_check.py`: range `15 → 30 m` and `10 → 25 m`; `B = 200 MHz`; `T_coh = 25/50 ms`; level sweep with `g = 2.0`, clip `±1`; matched filter with gain/clip).
4. **5 min:** record/explain aloud: *"Why can the range peak be correct while amplitude is wrong?"* (worked script below — say yours first, then compare).
5. **10 min:** score against `MOCK.md`'s answer key using the 0/1/2 rubric. Target **18/24** with no zero on Q1, Q2, Q5 or Q6 (Q5/Q6 come on Day 2).

**Worked Q1–4 answers (say them closed-book first, then compare; numbers reworked in `day1_closed_book_check.py`)**
- [x] **Q1 — "Received power falls 6 dB when distance doubles. What do you check before accepting the measurement?"**
  - Direct answer: for a fixed point reflector in free-space **monostatic** radar, expect about **−12.04 dB**, not −6 dB, because outward flux falls `1/R²` and returning scattered flux falls another `1/R²` (`P_r ∝ Pt Gt Gr λ² σ / ((4π)³ R⁴ L)`); `10log10(2⁻⁴) = −12.04 dB`. A −6 dB observation is the one-way `1/R²` law (or a 3 dB/6 dB voltage-vs-power confusion).
  - Physical check: `15 → 30 m` gives `−12.04 dB`; `10 → 25 m` (2.5×) gives `−40log10(2.5) = −15.92 dB`.
  - Discriminating checks (before blaming physics): power vs voltage/amplitude convention, AGC/gain setting or calibration drift, actual measured range (instrument delay), target RCS/aspect, multipath, and noise-floor subtraction. An injected-level sweep and a known fixed reflector separate gain error from propagation (`lab02`, `lab03`).

- [x] **Q2 — "Which changes improve resolution in range, speed and angle? What does zero padding do?"**
  - Direct answer: increase usable **bandwidth** `B` for range (`delta_R = c/(2B)`), increase **coherent observation time** `T_coh` for velocity (`delta_v = lambda/(2*T_coh)`), and increase **projected aperture / array geometry** for angle; **zero padding only interpolates** the sampled spectrum, it does not improve physical resolution.
  - Numbers: `B = 200 MHz` → `0.7495 m`; `lambda = 5 mm`, `T_coh = 25 → 50 ms` halves `delta_v` from `0.10` to `0.05 m/s`; in `lab04a`, padding `7.4` cycles from `64` to `1024` points moves the display peak from bin `7.0` to `7.375` without extending the 64-sample record.
  - Discriminating test: place **two close returns** (in range, velocity or angle) and vary `B`, `T_coh` or aperture; compare valley depth / main-lobe width. A single fine-grid peak after padding is not resolution (`lab05b`, `lab04a`).

- [x] **Q3 — "A pulse has good timing but distorted amplitude. How do you separate clipping from a constant gain error?"**
  - Direct answer: do a **level sweep** and look at the input→output slope plus raw codes/spectra. A constant complex gain `g` preserves the linear slope (a flat dB offset: `g = 0.8` → `−1.94 dB`, phase `+20°` if complex) and is invertible with `1/g`; clipping is many-to-one, flattens the slope once the peak hits full scale, and creates harmonics (`g = 2.0`, clip `±1`: `A = 0.6` clips `37.3%`, recovered peak pinned at `0.500`, H3 `−23.75 dBc`; `A = 0.8` → `57.0%`, H3 `−15.37 dBc`).
  - Discriminating check: attenuate upstream by a known amount and repeat. If the shape/dB slope returns linearly, it was a fixed gain/headroom issue; if the flat top and harmonics persist relative to full scale, the stage is saturating. Compare raw ADC codes and the spectrum for harmonics (`lab03c`, `day1_closed_book_check.py` Part C).

- [x] **Q4 — "When would you compare pulsed and FMCW options differently? What does a stationary return look like after dechirping?"**
  - Direct answer: compare on **minimum range / TX-to-RX leakage and blanking**, peak-power vs average-power (duty cycle), unambiguous range/Doppler, receiver linearity and sweep linearity. A stationary delayed chirp after dechirping is a **constant beat tone at `fb = S*tau` with zero slow-time Doppler**, so `R = c*fb/(2S)`; a moving target adds `fD = 2v/lambda` (sign from the mixer convention).
  - Numbers: `B = 300 MHz / 80 us` → `S = 3.75e12 Hz/s`; `12 m` → `tau = 80 ns` → `fb = 300 kHz`, bin `24` at `1.6 MS/s, 128` samples (`lab05d`). Pulsed `T_p = 2 us` + `1 us` recovery hides echoes inside `450 m` (`lab05c`), whereas FMCW has no TX blanking but has beat-band (`R_max = c*fs/(4S)`) and Doppler-aliasing limits.

**Reworked calculation with different numbers (verified: `day1_closed_book_check.py`)**
- [x] Part A (Q1 rework): `15 → 30 m` = `-12.04 dB`; `10 → 25 m` = `-15.92 dB` (all `TEST ... PASS`).
- [x] Part B (Q2 rework): `B = 200 MHz` → `0.7495 m`; `25/50 ms` → `0.10/0.05 m/s`.
- [x] Part C (Q3 rework): level sweep `A = 0.2…0.8` with `g = 2.0`, clip `±1` → peak `0.2, 0.4, 0.5, 0.5, 0.5`, H3 `-23.75 dBc` at `0.6`, `-15.37 dBc` at `0.8`; constant `g = 0.8` flat `-1.94 dB`.
- [x] Part D (range-vs-amplitude): clean / `0.8∠+20°` gain / gain + clip `±0.5` all give matched-filter lag `10` = `100 ns` = `15.000 m`, while peak amplitude goes `200.00 → 160.00 (+20.00°) → 118.35 (+18.99°)` with `85.1%` of I/Q components clipped.

**2-minute recording script — "Why can the range peak be correct while amplitude is wrong?"**
> "Range and amplitude are calibrated by different properties of the same matched-filter output. The **lag** of the peak is set by **timing**: with the correct sample rate, known instrument delay and a linear chirp, correlating the echo with the conjugate time-reversed transmit pulse puts the maximum at `delay + N − 1`; in `day1_closed_book_check.py` that is lag `10` samples = `100 ns` → `15.000 m`. The **height and phase** of the peak are set by **gain and linearity** along the path: a constant complex gain `0.8∠+20°` leaves the lag at `10` but changes the peak from `200.00` to `160.00∠+20°` — a reversible calibration error. Hard clipping at `±0.5` also leaves the peak at lag `10` (`15.000 m`) while reducing it to `118.35` and raising sidelobes/harmonics, because saturation is many-to-one and cannot be undone by gain. So a correct range peak proves the delay model and peak indexing are consistent; it does **not** prove power calibration, headroom or linearity. To verify amplitude independently I would sweep injected level, inspect raw ADC codes and harmonics, and calibrate gain/phase at the operating frequency and level, then re-check on an independent test signal (Blocks 2–3)."

**Scoring rubric (from `MOCK.md`, use only after your attempt)**
- `0` = wrong or unsupported; `1` = sound principle; `2` = sound principle plus a quantitative check or discriminating measurement.
- Rehearsal target: **18/24** with no zero on Q1, Q2, Q5, Q6; independently require two truthful professional examples (Block 7).

**Block 8 notes (our worked run — personalise with your own closed-book answers and score)**
- Prediction: Q1 should be `-12.04 dB` for doubled monostatic range (not `-6 dB`); Q2 should tie range to `B`, speed to `T_coh`, angle to aperture, and zero padding to interpolation only; Q3 should use a level sweep to separate a flat dB offset from saturation + harmonics; Q4 should give `fb = S*tau` with zero Doppler for a stationary chirp; and gain/clipping should move matched-filter amplitude while leaving lag (range) unchanged.
- Observation: `.venv/bin/python day1_closed_book_check.py` → `15 → 30 m: -12.04 dB`, `10 → 25 m: -15.92 dB`; `B = 200 MHz: 0.7495 m`, `25/50 ms: 0.10/0.05 m/s`; level sweep peaks `0.2/0.4/0.5/0.5/0.5`, H3 `-23.75 dBc` at `A = 0.6`, constant gain offset `-1.94 dB`; matched-filter lag `10` / `15.000 m` with peaks `200.00 → 160.00 → 118.35`. All `TEST A/B/C/D PASS` and combined guard passed.
- Explanation: two-way spreading (`1/R⁴`), resolution set by observation aperture (`B`, `T_coh`, antenna size) rather than sample-grid interpolation, invertibility of linear gain vs many-to-one clipping, and the separation of delay (lag) from amplitude/linearity in a coherent matched filter.
- Uncertainty: your own closed-book score against `MOCK.md` (leave blank until attempted); which question felt slowest under time pressure; whether the 5-minute receiver-chain drawing missed any boundary or unit; and how confidently you can deliver the 90-second KAT-7 story from Block 7 without notes.

---

## Day 2 — Build and break a small MIMO model

**Day 2 pass check (end of day):**
- [ ] Can produce the eight virtual coordinates for Tx `[0,4]`, Rx `[0,1,2,3]`.
- [ ] Can predict the sign-reversal test.
- [ ] Can explain why an aliased Doppler estimate can corrupt angle.
- [ ] Can explain why 100 false alarms in 100,000 independent noise trials at p=0.001 is an expectation, not an exact count.

### Block 1 (08:00) — Spatial sampling
- [ ] Read manual topics **41–43, 46–47**.
- [ ] Refine `lab06.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab06.py`
- [ ] Derive: path difference `d*sin(theta)` (broadside reference), phase step `2*pi*d*sin(theta)/lambda`. At `d=lambda/2`, 30° → `pi/2`.
- [ ] Derive why a phase ramp resembles pointing error.
- [ ] Distinguish **aperture** from **angle grid spacing**.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 1 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** understand how element spacing creates phase differences and how a steering vector "points" the array.

**Read (15 min) — topics 41–43, 46–47 key takeaways**
- **41 Antenna array:** known element positions + channel mapping. Reversing channel order can mirror angle.
- **42 Array processing:** compare measured phase/delay across channels to expected steering pattern.
- **43 Beamforming:** apply phase/delay weights for a trial direction and sum; scan directions to find peak response.
- **46 Angular resolution:** improves with larger aperture (and SNR-dependent estimation quality differs from beam width).
- **47 DOA:** estimate direction of arrival from phase differences / covariance / subspace methods depending on method.

**Derive (15 min)**
- [ ] Path difference between adjacent elements spaced by `d`: `delta = d*sin(theta)` (broadside reference, far-field plane wave).
- [ ] Phase step: `phi = 2*pi*delta/lambda = 2*pi*d*sin(theta)/lambda`.
- [ ] For `d=lambda/2`, `theta=30°`: `phi = pi*sin(30°)=pi/2` (90°).
- [ ] A constant per-element phase ramp looks like a direction; an unintended phase ramp (calibration error) looks like pointing error.

**Experiment (20 min) — `lab06.py`**
- Run: `.venv/bin/python lab06.py`
- Expected: `Forward and reversed (deg) [30, -30]`
- What code does: 8 elements, half-wavelength spacing (`m = 0..7`), builds steering vectors over -90..90°, tests a 30° signal; reversing element order flips sign.
- Change-one-thing experiments:
  - [ ] Change source angle (modify `0.5` in `x = np.exp(1j*np.pi*0.5*m)`) and predict result.
  - [ ] Try a spacing different from `lambda/2` (change phase factor) and see ambiguity/grating effects appear.
  - [ ] Add small random phase noise to `x` and see if peak angle still holds.

**Explain aloud (10 min)**
- [ ] Why does reversing channel order flip the angle?
- [ ] What is the difference between aperture and angle grid spacing?
- [ ] Why can a phase ramp be mistaken for pointing direction?

**Block 1 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 2 (09:00) — Virtual geometry
- [ ] Read manual topics **44–45**.
- [ ] Work through `MIMO.md` Part 1.
- [ ] Compute virtual coordinates yourself for Tx `[0,4]`, Rx `[0,1,2,3]` (expect contiguous 0..7).
- [ ] Compute for Tx `[0,1]`, Rx `[0,1,2,3]` (expect overlap / only 5 distinct positions).
- [ ] Draw both layouts.
- [ ] Explain: duplicate measurements may help noise averaging but do not extend aperture.
- [ ] Explain difference between concurrent communications streams and distinguishable radar transmit paths.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 2 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** understand why MIMO virtual-array positions come from Tx+Rx coordinate sums, and why overlap wastes aperture.

**Read (15 min) — topics 44–45 key takeaways**
- **44 Phased array / virtual array:** virtual element position (in spacing units) is `tx + rx` for a colocated narrowband far-field model.
- **45 MIMO radar:** distinguishable transmit paths (time/frequency/code separation) create multiple Tx-Rx phase measurements; this is different from comms spatial multiplexing.

**Derive (15 min) — do by hand**
- [ ] Tx `[0,4]`, Rx `[0,1,2,3]`:
  - Tx=0 -> 0,1,2,3; Tx=4 -> 4,5,6,7; union = 0..7 (8 unique contiguous positions).
- [ ] Tx `[0,1]`, Rx `[0,1,2,3]`:
  - Tx=0 -> 0,1,2,3; Tx=1 -> 1,2,3,4; union = 0..4 (5 unique, overlaps at 1,2,3).
- [ ] Draw both on a number line.

**MIMO.md Part 1 notes**
- Assumptions stated in MIMO.md: coherent colocated array, single far-field reflector, identical elements, constant radial speed, narrowband spatial model.
- In this convention, response uses `exp(j*pi*(tx+rx)*sin(theta))` with half-wavelength spacing units.

**Explain aloud (10 min)**
- [ ] Why does overlap reduce aperture?
- [ ] Why can duplicate measurements still help SNR but not resolution?
- [ ] What makes MIMO radar different from "more transmit power"?

**Block 2 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 3 (10:15) — Build the MIMO starter
- [ ] Follow `MIMO.md` Part 2.
- [ ] Implement the 3 missing expressions in `starter.py` (do not copy from `mimo.py` first).
- [ ] Before running, sketch array axes and predict numerical bins.
- [ ] Refine `starter.py` into teaching/test-report style as you complete it (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python starter.py`
- [ ] Compare with `mimo.py` only after attempting.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 3 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** implement the core MIMO angle/Doppler-correction/steering pieces yourself.

**Read (15 min) — MIMO.md Part 2**
- Data cube shape: `(M, 2, 4, N) = (32 cycles, 2 Tx slots, 4 Rx, 128 fast samples)`.
- Parameters: `c=3e8`, `fc=24 GHz`, `lambda=12.5 mm`, `B=300 MHz`, `ramp 80 us`, slot `T=100 us`.
- Fast sample axis gives beat/range; cycle axis gives Doppler; Tx slot gives transmit path; Rx gives receive channel.
- Range bin width 0.5 m; per-Tx interval 2T; velocity spacing 0.9765625 m/s; unambiguous velocity interval [-15.625, 15.625) m/s.
- For k=10 expect range bin 24 and Doppler index 26 after shift.
- Slot 1 is late by `T`: remove `2*pi*fD*T = pi*k/M` radians before combining.

**The 3 expressions in `starter.py`**
1. `p = ...`  -> virtual positions (sum Tx and Rx positions, then flatten). Expect `[0..7]`.
2. `s[1] *= ...` -> remove motion phase from second Tx slot (`exp(-1j*pi*k/M)`).
3. `power = ...` -> squared magnitude of complex spatial inner product (`abs(A.conj() @ s.ravel())**2`).

**Before running (predict)**
- [ ] Range bin? (24)
- [ ] Doppler index k after shift? (10, i.e. index 26 before/after convention as used in code)
- [ ] Angle? (20°)

**Run and verify**
- Run: `.venv/bin/python starter.py`
- Expected: prints `24 10 9.765625 20.0` (or similar) and passes assertion.

**Common mistakes**
- Using `A @ s` instead of `A.conj() @ s` (conjugation matters for phase alignment).
- Forgetting to flatten/ravel consistently.
- Applying correction with wrong sign.

**Block 3 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 4 (11:15) — Diagnose MIMO behavior
- [ ] Refine `mimo.py` into teaching/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard) while keeping diagnostic cases clear.
- [ ] Run: `.venv/bin/python mimo.py`
- [ ] Follow `MIMO.md` Part 3. Predict each result before reading outputs.
- [ ] Do the stationary case (expect same angle both ways).
- [ ] Do `k=10` and `k=-10` (bias changes sign with motion; corrected gives 20°).
- [ ] Do receiver ramp / known inverse calibration.
- [ ] Do reversed receiver order (channel mapping fault).
- [ ] Do wrong Tx spacing / matched geometry.
- [ ] Do aliased `k=20` case.
- [ ] Record **one successful correction** and **one failed correction**.
- [ ] If short on time, prioritize the signed-velocity experiment over advanced algorithms.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 4 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** learn to discriminate causes of angle error by controlled experiments (motion, calibration, mapping, geometry, aliasing).

**Run**
- `.venv/bin/python mimo.py`

**Predict -> observe table (fill in)**
| Case | Your prediction | Observed | Why |
|---|---|---|---|
| stationary k=0 | 20° both ways |  | no motion phase to correct |
| k=+10 corrected=False/True | bias / 20° |  | motion phase between Tx slots |
| k=-10 corrected=False/True | opposite bias / 20° |  | sign flips with velocity |
| rx phase ramp 0.5 rad/elem | biased |  | channel phase error |
| known ramp removed | 20° |  | calibration applied |
| reversed rx order | wrong sign/mirror |  | mapping error |
| wrong geometry (spacing 1 but processed as 4) | wrong angle |  | model mismatch |
| matched geometry | 20° |  | geometry matches |
| aliased k=20 | velocity folds negative, angle wrong |  | Doppler alias -> wrong phase correction |

**Key interpretations**
- A correction can fix the right fault and fail on the wrong fault (record one of each).
- "Corrected" only means the motion-phase term was handled; it does not fix calibration/mapping/geometry/aliasing.
- Aliasing corrupts angle because inter-slot phase correction uses the wrong Doppler bin.

**Explain aloud (10 min)**
- [ ] Which experiment distinguishes motion-phase error from calibration error?
- [ ] Why does k=-10 mirror the bias?
- [ ] Why does wrong geometry still produce a strong-looking peak sometimes?

**Block 4 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 5 (13:00) — Detection / CFAR
- [ ] Read manual topics **49–50**.
- [ ] Complete `ca_threshold` in `practice/tasks.py`.
- [ ] Run: `.venv/bin/python practice/check.py` (both checks should pass).
- [ ] Refine `lab07.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab07.py`
- [ ] Derive: for independent exponential powers, conditional false alarm `exp(-alpha*mean/mu)`; averaging over N training cells gives `(1+alpha/N)^(-N)`; invert for `alpha`.
- [ ] Explain guard cells (exclude main-lobe leakage) and why nearby strong returns bias threshold high.
- [ ] Note: ordered statistics can help contaminated windows but need their own scale.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 5 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** understand detection as a threshold decision under noise statistics (CFAR), not "pick the biggest peak".

**Read (15 min) — topics 49–50 key takeaways**
- **49 Detection theory:** decide signal-present vs noise-only with tradeoff between false alarms and misses; threshold controls operating point.
- **50 CFAR:** set threshold from local training cells to maintain roughly constant false-alarm rate as noise level changes; guard cells protect CUT from target leakage.

**Derive (15 min) — CA-CFAR scale**
- [ ] Noise power model (exponential): `P(x > T | mu) = exp(-T/mu)`.
- [ ] Set `T = alpha * z` where `z` is estimated noise level.
- [ ] With average of `N` independent exponential training cells, false alarm probability becomes `P_FA = (1 + alpha/N)^(-N)`.
- [ ] Invert: `alpha = N*(P_FA^(-1/N) - 1)`.

**Coding task — `practice/tasks.py` `ca_threshold`**
- Inputs: `samples, index, guard, training, pfa`.
- Steps:
  1. Build left/right training windows excluding guard cells around `index`.
  2. Collect training samples (both sides) and compute mean.
  3. Compute `alpha = N*(pfa**(-1/N)-1)` with `N = number of training samples`.
  4. Return `alpha * mean`.
- Run: `.venv/bin/python practice/check.py` (expect `Both checks passed`).

**Experiment (10 min) — `lab07.py`**
- Run: `.venv/bin/python lab07.py`
- Expected: `Scale, false alarms, expected SD 8.639 100 9.99` (count varies slightly only if RNG/code changes), `Target pass fractions 0.93 0.0`, `Updated position (m) 10.8`.
- Notice: false alarms are near `M*p` (100 out of 100000 at p=0.001) — an expectation, not an exact count.

**Explain aloud (10 min)**
- [ ] Why do guard cells exist?
- [ ] Why can a nearby strong target make CFAR miss a weak one?
- [ ] Why is "100 false alarms out of 100000 at p=0.001" not proof the detector is perfect?

**Block 5 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 6 (14:00) — Tracking
- [ ] Read manual topics **52–54**.
- [ ] Do the hand calculation: position 10 m, prior variance 4 m², measurement 11 m, measurement variance 1 m² → gain 4/5, updated position 10.8 m. Reverse variances → 10.2 m.
- [ ] Explain predict step `x + v*dt` and how process noise increases predicted uncertainty.
- [ ] Describe a missed detection: prediction only, growing covariance, eventual track deletion under a chosen policy.
- [ ] Connect to `lab07.py` tracker update line.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 6 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** understand tracking as uncertainty management over time (predict + update), not just connecting dots.

**Read (15 min) — topics 52–54 key takeaways**
- **52 Target tracking:** associate detections over time, maintain state estimate (position/velocity etc.), handle missed/false detections.
- **53 Kalman filtering:** predict state forward; update with measurement weighted by uncertainty (Kalman gain).
- **54 Sensor fusion:** combine measurements/sensors with known uncertainty/timing/frame conventions.

**Derive (15 min) — 1D Kalman update**
- [ ] Prior: `x=10`, variance `P=4`. Measurement: `z=11`, variance `R=1`.
- [ ] Gain `K = P/(P+R) = 4/5 = 0.8`.
- [ ] Updated `x' = x + K*(z-x) = 10 + 0.8*(1) = 10.8`.
- [ ] Reverse variances (`P=1, R=4`): `K=0.2`, `x'=10.2` (trust prior more).
- [ ] Predict step intuition: `x_pred = x + v*dt`; process noise increases uncertainty because motion/model is imperfect.

**Experiment (20 min) — connect to `lab07.py`**
- Run: `.venv/bin/python lab07.py`
- Last line is the same update: `Updated position (m) 10.8`.
- Mental experiment: if measurement is missing, skip update and keep prediction; covariance grows; after N misses delete track (policy choice).

**Explain aloud (10 min)**
- [ ] What does Kalman gain mean intuitively?
- [ ] What happens when detections are missed repeatedly?
- [ ] Why does "track" not mean "truth"?

**Block 6 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 7 (15:15) — Integration / angle methods
- [ ] Refine `lab10.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab10.py`
- [ ] Contrast `lab10.py` assumptions with `mimo.py`.
- [ ] Explain what happens when two objects share a range and velocity cell.
- [ ] Explain (conceptually): conventional scan uses steering-vector correlations; MVDR needs reliable covariance estimate; MUSIC relies on useful signal/noise subspace separation.
- [ ] Note why one snapshot alone does not establish that. **Defer implementing them.**
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 7 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** connect the pipeline end-to-end (range-Doppler-angle) and understand method assumptions.

**Experiment (20 min) — `lab10.py`**
- Run: `.venv/bin/python lab10.py`
- Expected: `Bins 10 4`, `Range (m), speed (m/s), angle (deg) [15.      1.5625 30.0025]`
- What it does: builds synthetic 3D cube (fast sample, chirp, channel), FFT2 to range-Doppler, picks strongest cell, estimates angle from inter-channel phase via `vdot`.

**Contrast with `mimo.py`**
- `lab10.py`: simple one-snapshot phase-step angle estimate after RD peak; no TDM Tx-slot motion correction issue in same way.
- `mimo.py`: TDM MIMO virtual array (Tx/Rx combinations), explicit motion-phase correction between Tx slots, steering-vector scan over angle grid.

**Concepts to answer (no implementation)**
- [ ] Two objects in same range+velocity cell: their spatial responses sum; single-peak picker/phase estimate can fail or return misleading angle.
- [ ] Conventional scan: correlate snapshot with steering vectors (what we did conceptually in MIMO scan).
- [ ] MVDR: adaptive weights minimize interference while preserving look direction; needs good covariance estimate.
- [ ] MUSIC: uses signal/noise subspace separation; needs enough snapshots/rank/SNR and model assumptions.

**Explain aloud (10 min)**
- [ ] Why is one snapshot not enough to trust MVDR/MUSIC?
- [ ] What assumption breaks when two targets share RD cell?

**Block 7 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 8 (16:15) — MIMO rehearsal
- [ ] Answer MOCK questions **5–8** (closed book, no key).
- [ ] Give a 90-second walkthrough of your own `starter.py`/MIMO modifications.
- [ ] State exactly: what was provided, what you changed, what the results cannot show.
- [ ] Check answers against `MOCK.md` key after attempting.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 8 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** explain the MIMO story clearly and defensibly.

**Sequence (60 min)**
1. **20 min:** answer MOCK Q5-8 closed book.
2. **15 min:** 90-second walkthrough of your `starter.py`/MIMO work.
3. **10 min:** state "provided / changed / cannot show".
4. **15 min:** check key and correct one weak answer.

**Walkthrough script template (90 s)**
- Provided: synthetic TDM MIMO simulator and starter scaffold.
- Changed: filled virtual-position sum, Tx-slot motion-phase correction, steering-vector inner-product power.
- Result: recovered expected bin/velocity/angle in nominal case; diagnosed motion/calibration/mapping/geometry/aliasing failure modes.
- Cannot show: real hardware effects (coupling, phase noise, multipath, calibration drift, true SNR/CFAR detection performance).

**Self-check hints for Q5-8 (after attempt)**
- Q5: virtual array = Tx+Rx coordinate sums; overlapping layout gives 5 unique positions not 8.
- Q6: stationary and opposite-sign speed tests discriminate motion-phase bias.
- Q7: Doppler alias -> wrong phase correction branch.
- Q8: strongest peak is not occupancy proof; check persistence/background/labels/CFAR behavior.

**Block 8 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Optional MIMO extension (if time/energy remains)
- [ ] Set `k=6.4` (or reason about it): predict nearest bin, compute residual phase `pi*(6.4-6)/32`, report angular error.
- [ ] Repeat at zero speed with a calibration error.
- [ ] Explain which test distinguishes the faults.

---

## Day 3 — Demonstrate senior engineering judgement

**Day 3 goal:** be able to make a defensible measurement claim, explain tradeoffs, and verify/investigate failures.

### Block 1 (08:00) — Requirements
- [ ] Read manual topics **01–02, 65, 71**.
- [ ] For an indoor cart sensor, turn "reliable at 12 m" into questions: target, aspect, detection rate, false alarms per hour, update interval, environment, reference uncertainty.
- [ ] Choose example values and label them **assumptions**.
- [ ] Define a held-out test.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 1 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** turn vague product language into testable engineering requirements.

**Read (15 min) — topics 01–02, 65, 71**
- 01/02: requirement must be measurable; acceptance criterion must define denominator/conditions.
- 65/71: verification/validation mindset - verify against defined requirement; validate against real intended use.

**Exercise (35 min) — "reliable at 12 m" for indoor cart sensor**
Ask/define:
- [ ] Target: what cart/person/object? size/orientation/material (RCS aspect dependence)?
- [ ] Environment: empty aisle, clutter, multipath, other carts, humidity/temperature?
- [ ] Geometry: radial/tangential motion, min/max range, angle coverage.
- [ ] Performance: Pd (detection probability), Pfa / false alarms per hour, max range error, update interval.
- [ ] Conditions: mounting height, sensor pose, interference.
- [ ] Reference truth: how measured (tape/laser tracker) and its uncertainty.

**Example assumption set (label as assumptions)**
- "Detect cart (RCS ~0 dBsm equivalent assumption) at 1-12 m in indoor aisle, 90% Pd per frame, <=1 false alarm/hour, 10 Hz updates, range error <=0.2 m RMS, clear line of sight; held-out aisle/layout not used for tuning."

**Held-out test**
- [ ] Define data/scenes kept out of tuning.
- [ ] Define pass/fail metric and denominator (frames/seconds/trials).

**Block 1 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 2 (09:00) — Compute budget
- [ ] Read manual topics **58–63**.
- [ ] Refine `lab08.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab08.py`
- [ ] Derive: 4 receivers at 1.6 MS/s, 16-bit I + 16-bit Q → 25.6 MB/s while sampling; 80% duty → 20.48 MB/s average before headers.
- [ ] Derive: 64 slots × 128 samples × 4 channels × 4 bytes = 131,072 bytes/frame; divide by 6.4 ms to cross-check.
- [ ] Note: TDM alternates transmitters, so do not double count.
- [ ] Discuss buffering, clock domains, fixed-point saturation, memory copies, worst-case latency before choosing FPGA/CPU.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 2 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** reason about data rates/latency/memory like a systems engineer.

**Read (15 min) — topics 58–63**
- 58 system integration; 59 performance; 60 throughput; 61 memory; 62 computational efficiency; 63 FPGA/CPU/GPU allocation.

**Derive (15 min)**
- [ ] 4 rx * 1.6 MS/s * 2 bytes (I) * 2 (Q? 16-bit I + 16-bit Q = 4 bytes/sample) = 4*1.6e6*4 = 25.6 MB/s while sampling.
- [ ] 80% duty => 20.48 MB/s average (before headers/metadata).
- [ ] Frame: 64 slots * 128 samples * 4 channels * 4 bytes = 131072 bytes = 128 KiB.
- [ ] Frame period 6.4 ms => 131072/0.0064 = 20.48 MB/s (matches).
- [ ] TDM alternates transmitters: same receiver stream, do not double-count.

**Experiment (20 min) — `lab08.py`**
- Run: `.venv/bin/python lab08.py`
- Expected: `MiB per frame 2.0` (note: this lab uses a different synthetic frame shape than the derivation above), `Backlog at 2 s (ms) 200`, `Last latency (ms) 220`.
- Interpretation: processing slower than arrival grows backlog/latency. Buffering helps bursts, not sustained overload.

**Explain aloud (10 min)**
- [ ] When does buffering fail?
- [ ] What must be measured before choosing FPGA vs CPU?
- [ ] Where can fixed-point saturation or memory copies hurt?

**Block 2 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 3 (10:15) — Verification
- [ ] Read manual topics **64, 70–72**.
- [ ] Refine `lab09.py` into lab/test-report style (docstring, comments, human-readable output, explicit PASS/FAIL tests, compact assert guard).
- [ ] Run: `.venv/bin/python lab09.py`
- [ ] For an angle bias, separate: static channel offsets, cable delay, reversed mapping, and motion using a stationary reference, a frequency sweep, and opposite motions.
- [ ] Discuss repeatability across units/temperature, fixture drift, calibration version, retest policy.
- [ ] Keep these as **proposed tests only** (no invented faults/results).
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 3 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** design discriminating tests; don't confuse calibration/geometry/motion errors.

**Read (15 min) — topics 64, 70–72**
- 64 manufacturability; 70 measurement validation; 71 validation/performance validation; 72 production testing.

**Experiment (20 min) — `lab09.py` (timing alignment)**
- Run: `.venv/bin/python lab09.py`
- Expected: `Mean residuals (m) [-0.07  0.03]`
- Meaning: naive comparison uses wrong time alignment (bias ~-0.07 m from 0.05 s timestamp offset * 2 m/s minus small effect); interpolation/alignment reduces error.

**Angle-bias diagnostic matrix (proposed tests only)**
- [ ] **Static channel offsets:** stationary reference at known angle; measure per-channel phase/gain; apply calibration; recheck on independent angle/frequency.
- [ ] **Cable delay:** frequency sweep / multi-tone; delay appears as phase slope vs frequency.
- [ ] **Reversed mapping:** known off-axis source; swap channels in software mentally/test mapping; mirrored angle indicates reversal.
- [ ] **Motion-induced bias (TDM/MIMO):** stationary vs +v vs -v at same angle; sign-dependent bias suggests timing/motion correction issue.

**Production/repeatability discussion**
- [ ] Repeat across units, temperature, fixtures; track calibration version; define retest triggers and uncertainty.

**Block 3 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 4 (11:15) — Evidence / professional stories
- [ ] Prepare **KAT-7** story (90 seconds, then 5 minutes with diagram). Focus on lab correlator verification using signal generators and spectrum analysers.
- [ ] Prepare **SKA-Low** story (90 seconds, then 5 minutes with diagram). Choose a specific integration decision.
- [ ] For each: highlight interface/decision you owned; answer what someone else owned.
- [ ] Complete both evidence sheets (template below).
- [ ] Do not invent a fault or claim ownership of complete architecture.

#### Block 4 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** two truthful, scoped stories that map your RF/systems experience to radar measurement confidence.

**Story structure (both KAT-7 and SKA-Low)**
- Context (one sentence)
- Your role / interface owned
- Input/stimulus + expected result (units)
- What you measured/observed
- Alternative explanation considered
- Deciding measurement / action
- Outcome and limitation
- What someone else owned

**KAT-7 anchor (from START-HERE)**
- Lab correlator verification using signal generators and spectrum analysers.
- Keep it concrete: what was injected, where measured, what compared.

**SKA-Low anchor**
- Choose one specific integration decision (not whole architecture).

**Practice**
- [ ] 90-second version (no diagram)
- [ ] 5-minute version (with simple block diagram)
- [ ] Fill evidence sheet templates at bottom of TODO

**Guardrails**
- No invented faults/numbers/ownership.

**Block 4 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 5 (13:00) — Whiteboard practice
- [ ] Start with the cart case. Ask for missing performance criteria.
- [ ] Draw the chain, add rates, choose one failure injection, describe a pass condition.
- [ ] Repeat with pulsed sensing.
- [ ] Practice format: short answer first, then offer derivation.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 5 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** practice senior-style systems reasoning on a whiteboard.

**Case A — indoor cart sensor (FMCW-style)**
- [ ] Ask missing criteria: range, Pd/Pfa, update rate, environment, target RCS/aspect, accuracy vs resolution.
- [ ] Draw chain: clock -> chirp synth -> PA/antenna -> scene -> antenna/LNA/mixer(LO) -> ADC -> range/Doppler FFT -> CFAR/detect -> tracker.
- [ ] Add rates: sample rate, chirp duration/interval, frame rate, data rate.
- [ ] Failure injection example: inject LO leakage / strong close reflector / timing offset / clipping; define expected symptom and pass condition.
- [ ] Pass condition example: "range error <= 0.2 m on >=95% of scheduled frames in held-out scene".

**Case B — pulsed sensing**
- [ ] Repeat with pulse TX/RX blanking, matched filter, range gate, PRI ambiguity.
- [ ] Failure injection example: wrong PRI assumption causes range alias; or ADC clipping hides weak target.

**Format**
- Short answer first (30-60 s), then offer derivation.

**Block 5 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 6 (14:00) — Challenge questions
- [ ] Use MOCK questions **9–12** (closed book).
- [ ] Record answers.
- [ ] Listen for: vague collective claims, unexplained acronyms, assumptions presented as measurements, excessive detail before conclusion.
- [ ] Rewrite the two weakest answers.
- [ ] Record prediction / observation / explanation / uncertainty.

#### Block 6 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** handle systems/debug/verification questions with structured, evidence-based answers.

**Questions (MOCK 9-12)**
- Q9: CFAR misses weak cart near strong one.
- Q10: frame every 6.4 ms, processing 8 ms serial.
- Q11: split receiver pipeline across FPGA/software; verify arithmetic.
- Q12: two units disagree after warm-up.

**Answer format (for each)**
- Direct answer (1 sentence)
- Physical/system reason
- Discriminating test/metric
- What you would log/inspect

**Self-check hints (after attempt)**
- Q9: inspect guard/training cells for masking/leakage; try smaller guard/OS-CFAR; recheck Pfa and Pd on independent scenes.
- Q10: 156.25 frames/s in > 125 frames/s out => backlog grows 31.25 frames/s; buffering only delays overflow; fix with profiling/parallelism/pipeline/bounded latency/drop policy.
- Q11: deterministic high-rate streaming near ADC/FPGA; flexible logic on CPU; verify with quantized-vs-float golden vectors, saturation/boundary cases.
- Q12: control inputs/clock/fixture/temp; swap channels; log gain/phase vs temp/cal version/unit ID; validate correction on held-out runs.

**Block 6 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 7 (15:15) — Full mock (60 minutes)
- [ ] Use `MOCK.md` without reading the key.
- [ ] Set timer for 60 minutes.
- [ ] Record the session (audio/video or transcript notes).
- [ ] Follow structure: intro (0–5), personal evidence (5–15), Q1-4 (15–28), Q5-8 (28–41), Q9-12 (41–55), your questions (55–60).

#### Block 7 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** simulate interview conditions.

**Rules**
- No notes, no answer key, no pausing to search.
- Speak first: direct answer -> physical reason -> one check/test.
- If unknown, say assumption and what measurement would resolve it.

**Timing**
- 0–5 intro (60-90 s) + "which parts of active radar have you personally built?"
- 5–15 KAT-7 test + SKA-Low decision (own role / others' role)
- 15–28 Q1-4
- 28–41 Q5-8
- 41–55 Q9-12
- 55–60 ask interviewer questions

**Capture**
- [ ] Record audio/video if possible.
- [ ] Mark timestamps where you rambled or guessed.

**Block 7 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

### Block 8 (16:15) — Review and stop
- [ ] Score the recording using MOCK key/rubric.
- [ ] Give each answer 0/1/2 (wrong/unsupported; sound principle; principle + quantitative check or discriminating measurement).
- [ ] Target: 18/24 with no zero on 1, 2, 5, or 6 (personal rehearsal target, not Neways scoring).
- [ ] Confirm two truthful professional examples are ready.
- [ ] Correct errors, repeat the weakest segment.
- [ ] Prepare two questions for Neways.
- [ ] **Stop studying new topics.**

#### Block 8 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** convert mock into targeted fixes, then stop.

**Scoring sheet**
| Q | Score (0-2) | Why | Fix |
|---|---:|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |
| 9 |  |  |  |
| 10 |  |  |  |
| 11 |  |  |  |
| 12 |  |  |  |
| **Total** |  /24 |  |  |

**Rules**
- No zero on 1,2,5,6.
- Rewrite/redeliver only the weakest segment; do not open new topics.

**Two questions for Neways (prepare)**
- [ ] Which subsystem would the senior engineer own first, and what is the first measurement/integration problem?
- [ ] How do modelling, hardware, and validation teams divide responsibility and handoff criteria?

**Block 8 notes (fill in during/after block)**
- Prediction:
- Observation:
- Explanation:
- Uncertainty:

---

## Optional Day 4 (only if needed, 90 minutes total)

Use only if a core calculation, professional example, or diagnostic explanation is still weak.
- [ ] **30 min** — Correct the one weakest technical point.
- [ ] **30 min** — Fresh oral case (new prompt, timed).
- [ ] **30 min** — Final rehearsal.
- [ ] Preserve rest.

#### Day 4 guide (work-through notes)
> **Refinement note (evolve as we go):** This guide is a working draft. When you work this block, capture what was confusing, what assumptions were missing, and what examples/calculations would make it quicker next time. We will refine this block after you complete it.
**Goal:** targeted repair, not more breadth.

- **30 min fix:** pick one weak point (calculation, evidence story, or diagnostic). Write the correct derivation/explanation and one discriminating test.
- **30 min oral case:** answer a fresh prompt timed (e.g., "debug an angle bias" or "design a cart-sensor acceptance test").
- **30 min rehearsal:** run the 90-second intro + one KAT-7 story + one hard technical answer.
- Stop. Rest before interview.

**Day 4 notes**
- Weak point fixed:
- Fresh oral case result:
- Final rehearsal result:
- Remaining uncertainty:

---

## Evidence sheet (complete twice: KAT-7 and SKA-Low)

Fill one line per item for each story. Leave unknown numbers out.

### Story 1: KAT-7 (lab correlator verification using signal generators and spectrum analysers)
- [ ] System purpose:
- [ ] Personal scope:
- [ ] Input stimulus or requirement:
- [ ] Predicted result and units:
- [ ] Observation:
- [ ] Alternative explanation:
- [ ] Deciding measurement:
- [ ] Action:
- [ ] Actual outcome:
- [ ] Limitation:

### Story 2: SKA-Low (specific integration decision)
- [ ] System purpose:
- [ ] Personal scope:
- [ ] Input stimulus or requirement:
- [ ] Predicted result and units:
- [ ] Observation:
- [ ] Alternative explanation:
- [ ] Deciding measurement:
- [ ] Action:
- [ ] Actual outcome:
- [ ] Limitation:

---

## After interview prep (later)
- [ ] Revisit `COURSE-REFINEMENT-NOTES.md` and refine this repo into a publishable 3-day course.
- [ ] Use notes captured during this run-through (what was confusing, what ran long, best aha moments).
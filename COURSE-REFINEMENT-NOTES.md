# Course Refinement Notes (do after interview prep is complete)

## Purpose
This document captures what to do **after** the current interview-prep pass through this repo is finished. The goal is to refine these materials into a publishable 3-day crash course that works as:

1. **A next step after a radar basics course** (for learners who know basic radar vocabulary and want to build engineering intuition + verification habits).
2. **A springboard for experienced engineers reapplying their skills into radar** (e.g., DSP, RF, software, systems, radio astronomy, instrumentation, controls) who need a fast, practical bridge into radar measurement thinking.

Do **not** rework the materials during interview prep except for personal study notes. Finish the course as-is first; then use the lived experience of completing it to refine the pacing, explanations, and exercises.

## Current state (baseline)
- **Core syllabus:** `START-HERE.md` (3 days × 8 one-hour blocks, fixed study rhythm, pass checks, evidence sheet).
- **Main reference:** `radar-engineering-worked-manual.md` (72 topics across 9 workflow stages, worked examples, verification actions, 10 labs).
- **Runnable labs:** `lab01.py`–`lab10.py` (small standalone NumPy scripts with assertions).
- **MIMO mini-project:** `MIMO.md`, `starter.py`, `mimo.py` (2-Tx/4-Rx TDM virtual-array thought experiment + diagnostics).
- **Practice exercises:** `practice/tasks.py`, `practice/check.py`, `practice/solutions.py`, `practice/occupancy.py`, `practice/compare.py`.
- **Mock interview:** `MOCK.md` (timed 60-minute script, answer key, self-scoring rubric, professional opening template).
- **Captured outputs:** `results.txt`.

## What to preserve (strengths)
- **Strong narrative spine:** "known RF signal → verified measurement" keeps topics connected.
- **Engineering-verification mindset:** units/reference planes, acceptance criteria, predict-before-observe, accuracy vs. resolution vs. precision, alternative explanations, discriminating tests.
- **Runnable, inspectable code:** small NumPy scripts; no heavy dependencies; easy to experiment by changing one variable at a time.
- **Good diagnostic exercises:** especially the MIMO sign/geometry/calibration/aliasing cases and the measurement-claim/CFAR/timing labs.
- **Honest scope control:** synthetic/simplified examples are labeled; limitations are stated (keep this in the public course).

## Refinement backlog (after completion)

### 1) Positioning & audience packaging
- [ ] Write a proper `README.md` with: course promise, who it is for, who it is *not* for, prerequisites, setup, time commitment, and learning outcomes.
- [ ] Define two explicit tracks/personas:
  - [ ] **Track A (next after radar basics):** learner knows basic radar terms and wants hands-on signal/measurement intuition.
  - [ ] **Track B (experienced engineer reapplying skills):** maps existing skills (DSP/RF/software/systems/instrumentation/test) to radar concepts and verification workflows.
- [ ] Add a "prerequisites" checklist (complex numbers/phasors, dB/linear math, FFT basics, Python+NumPy, basic waves/sampling).
- [ ] Add a "what you will be able to do after this course" list (concrete capabilities, not topic names).
- [ ] Separate **interview-prep** material from **public course** material (see section 6).

### 2) Structure & pacing (3-day publishable shape)
- [ ] Review actual completion time/effort per block based on the real run-through; adjust the 8-block/day plan to realistic pacing.
- [ ] Mark every topic/lab as **Core**, **Recommended**, or **Deep Dive / Reference** so learners don't drown in 72 topics.
- [ ] Create a "minimum viable 3-day path" (core only) and an "extended path" (core + selected deep dives).
- [ ] Add end-of-day recap checkpoints (what you should now be able to explain/demonstrate).
- [ ] Add a short "Day 0 / Setup" module (environment, NumPy check, how to run labs, how to use the study loop).

### 3) Content scaffolding & clarity
- [ ] Add bridge explanations where concepts appear abruptly: range–Doppler cube axes/conventions, CFAR guard/training cells, TDM MIMO slot-timing correction, dechirped FMCW model assumptions, tracking/update intuition.
- [ ] Add a consistent glossary (terms + units + common confusions: resolution vs accuracy vs precision; noise bandwidth vs sweep bandwidth; power vs amplitude dB; bin spacing vs resolution).
- [ ] Add "common mistakes / wrong mental models" callouts (e.g., zero-padding improves resolution; strongest peak means target; calibration fixes every angle error; buffering fixes throughput).
- [ ] For each lab, add: **goal**, **predicted outcome**, **how to run**, **what to change**, **what the result means**, **expected/typical output**.
- **Day 1 DSP comparison:** In `practice/compare.py`, seed 1 runs the fixed-reference checks; other seeds generate different scenes and skip those checks. Ask learners to predict how slow-time mean subtraction affects static and moving returns, then repeat with another seed. Explain that peak-to-median uses the whole map, not a local background estimate, and that the strongest peak alone does not establish occupancy. Include the configurable seed and seed-specific expected outputs when refining the exercise.
- **Synthetic occupancy demo:** From the repository root, run `.venv/bin/python practice/occupancy.py --demo`; use `--scenario idle`, `--scenario walking`, or `--scenario clutter` and `--seed` to explore repeatable examples. Ask learners to predict how the map and features will differ before comparing scenarios. Emphasize that the simplified model omits real-world effects, its normalized power values are not calibrated, and extracting features or a strongest peak is not an occupancy decision.
- [ ] Standardize notation/units across manual, labs, and MIMO material (document conventions in one place).
- [ ] Add small diagrams where text is doing too much work (signal chain, chirp/beat frequency, data cube axes, virtual array geometry, CFAR window, predict-update tracker loop).

### 4) Exercises, assessment & learner feedback
- [ ] Expand `practice/` into a small graded exercise set with automated checks (not just 2 tasks).
- **Practice checker report:** From the repository root, run `.venv/bin/python practice/check.py --report` for individual results and a summary; unfinished exercises are reported and cause a nonzero exit. Add `--reference` to check the reference solutions instead.
- **Reference solutions:** Encourage learners to attempt the exercises in `practice/tasks.py` before consulting `practice/solutions.py`. When reviewing the CA-CFAR reference, discuss its independent, equal-mean exponential noise-power assumptions, linear-power inputs and incomplete input validation; a threshold calculation alone is not a complete detector.
- **Learner exercises:** `practice/tasks.py` contains the implemented nominal range-resolution calculation and an intentionally unfinished `ca_threshold` exercise. Have learners identify the cell under test, guard cells and training cells, then derive the threshold multiplier before checking their work with `practice/check.py --report`. The two CFAR checks remain unfinished until the learner implements the function. Consider adding input-validation and edge-handling exercises without presenting the basic threshold as a complete detector.
- [ ] Add answer keys / worked solutions with reasoning (not only final code).
- [ ] Add short quizzes per stage (concept checks) and 1-2 "diagnose this plot/output" problems per day.
- [ ] Add a capstone mini-assessment: given a synthetic dataset/output, produce a measurement claim + uncertainty/failure modes + verification plan.
- [ ] Define pass criteria for the public course (separate from the interview mock scoring).

### 5) Assets for learning site / YouTube
- [ ] Convert the manual into lesson-sized pages/modules (the single large manual is good as reference, but heavy as lesson content).
- [ ] For each lesson, use a consistent template: **concept → why it matters → worked example → live code demo → experiment → checkpoint question**.
- [ ] Prepare visual assets/animations: RF chain, delay/range, chirp + dechirp beat, range FFT, range–Doppler map, antenna phase ramp, virtual array construction, CFAR sliding window, tracking covariance growth.
- [ ] Draft a YouTube series outline (video length, demo/script beats, on-screen code/output, recap).
- [ ] Add "pause and predict" moments in scripts/notebooks (aligns with existing pedagogy).

### 6) Interview-specific material (generalize / split)
- [ ] Move or clearly label interview-specific content (Neways references, 60-minute first-technical-conversation script, KAT-7/SKA-Low evidence-sheet prompts) as an optional **Interview Prep Appendix/Track**.
- [ ] Generalize the evidence sheet into a reusable "professional measurement story" template (system purpose, personal scope, stimulus, prediction, observation, alternative explanation, deciding measurement, action, outcome, limitation).
- [ ] Keep the mock as an optional module: "how to rehearse explaining radar measurements under interview pressure."

### 7) Repo hygiene & publishing readiness
- [ ] Add `README.md`, `requirements.txt` (or `pyproject.toml`), and a license.
- [ ] Remove/editor-ignore local artifacts (e.g., `.START-HERE.md.swp`) and add a `.gitignore`.
- [ ] Clarify `results.txt` (is it expected output, personal notes, or reference run?) or replace with `expected-outputs/` / notes template.
- [ ] Add a simple test/verification command for all labs/checks (e.g., a script or Make target) and note expected platform/Python version.
- [ ] Decide naming/packaging: standalone repo, course site content source, notebook bundle, or YouTube companion repo.
- [ ] Add attribution/context note for how the material was drafted and reviewed (and verify licensing/rights for any external references/figures before publishing).

## Suggested public 3-day shape (starting point)
Use this as a draft to validate after completing the course:

- **Day 1 — Signal to measurement:** requirements/acceptance, dB/link budget, noise/SNR, receiver impairments, sampling/FFT sanity, delay/range in pulsed and FMCW views. *Capstone:* explain a range estimate and one failure mode.
- **Day 2 — Range, Doppler, angle:** matched filter/pulse compression, range–Doppler map, velocity/ambiguity, array phase/steering, virtual array/MIMO diagnostics. *Capstone:* diagnose a wrong-angle case with a discriminating test.
- **Day 3 — Detection, tracking, and verification:** CFAR, simple tracking/update logic, occupancy/scene caution, compute/latency budget, calibration/validation mindset. *Capstone:* make a defensible measurement claim with a verification plan.

Keep the full 72-topic manual as a **reference companion**, not the mandatory Day 1-3 reading path.

## Notes to capture while completing the course (fill in later)
- [ ] Which blocks ran long/short?
- [ ] Which concepts needed extra prerequisites or drawings?
- [ ] Which labs gave the best "aha" moment?
- [ ] Which explanations were too interview-specific for a public audience?
- [ ] What bugs/confusions/trick wording should be fixed?
- [ ] What real-world examples best support experienced engineers switching into radar?

## Definition of done (for the published course)
- [ ] A new learner with stated prerequisites can complete the core 3-day path without external hand-holding.
- [ ] Every core lab runs cleanly with documented expected output.
- [ ] Core concepts have prediction/experiment/checkpoint loops.
- [ ] Interview-specific content is optional and clearly separated.
- [ ] The repo has clear setup, license, and navigation for both self-study and video-course companions.

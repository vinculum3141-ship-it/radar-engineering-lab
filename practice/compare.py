"""
Compare DC removal on synthetic range-Doppler maps (Block 6 companion)

Quick start
-----------
Requires Python 3 and NumPy. From the repository root, run:

    .venv/bin/python practice/compare.py
    .venv/bin/python practice/compare.py --seed 2

The script imports simulate() and range_doppler() from practice/occupancy.py.
It uses seed 1 by default, with the fixed-reference checks below. Other seeds
produce different scenes and noise, so those fixed-reference checks are skipped.

Reading the output
------------------
The four rows compare walking and clutter scenes, each before and after
slow-time mean subtraction. Range and velocity identify the strongest cell;
power is its linear map power, and peak/median is its power relative to the
median of the entire map in dB. The median is not a local background estimate.

Processing: simulate a scene -> optionally subtract each fast-time sample's
mean across chirps -> form the range-Doppler map -> locate its strongest cell
-> compare the peak power with the whole-map median. Each before/after pair
uses the same seed, so it starts from the same simulated samples.

The noise-peak interpretation below is based on knowing the synthetic scene;
the strongest cell alone does not establish what is present in a real scene.
Mean subtraction also attenuates sufficiently slow-moving returns, depending
on the observation interval and processing, not just stationary returns.

Experiments: predict the result first, then try another seed. For a stationary
person or different target speeds, change the relevant simulated return in
occupancy.py or build a separate scenario, then compare the results. The fixed
seed-1 checks are specific to the original, unmodified scenario.

What this script demonstrates
-----------------------------
Subtracting the slow-time (chirp) mean from the raw [chirp, fast-time] cube
removes static scatterers: in the 'clutter' scene the strong zero-Doppler
return at ~1.20 m vanishes and the strongest cell becomes a noise bin at
~9.89 m, -5.20 m/s with ~0.0013 power (only ~11 dB above the map median).
In the 'walking' scene the moving return at ~2.10 m, +1.30 m/s survives with
essentially unchanged power (~0.5203).

That is the key inference rule: subtracting the slow-time mean cannot tell a
stationary person from stationary clutter, and there is ALWAYS a largest cell
in noise. Report the strongest cell together with absolute power, local
background and persistence — never infer occupancy from the peak alone.

Given / assumed (practice/occupancy.py, seed = 1)
-------------------------------------------------
    f0 = 60 GHz (lambda = 5 mm), B = 1 GHz, fs = 2 MS/s, 200 samples/chirp
    64 chirps, PRI = 150 us -> T_coh = 9.6 ms, velocity bin = 0.2604 m/s
    Scenes: 'walking' (one mover plus static room returns),
            'clutter' (elevated noise plus strong static returns; no mover)
    Processing: Hann window on both axes, FFT2, fftshift on Doppler axis 0,
                positive beat bins only -> power [velocity, range].

Expected lesson
---------------
walking: 2.0985 m, +1.3012 m/s, power 0.5203 (with or without DC removal)
clutter, no DC:   1.1992 m, 0.0000 m/s, power 0.5054 (static clutter dominates)
clutter, with DC: 9.8932 m, -5.2047 m/s, power 0.0013 (noise peak, ~10.98 dB over median)
"""

import argparse

import numpy as np

from occupancy import simulate, range_doppler

SCENES = ("walking", "clutter")
REMOVE_OPTIONS = (False, True)


def peak_row(scene, remove_dc, seed=1):
    """Return (range_m, velocity_m_s, power, peak_to_median_db) of strongest cell."""
    x = simulate(scene, seed=seed)
    if remove_dc:
        # Subtract mean across slow time (axis 0 = chirps), per fast-time bin.
        x = x - x.mean(axis=0, keepdims=True)
    power, ranges, velocity = range_doppler(x)
    i, j = np.unravel_index(power.argmax(), power.shape)
    peak = float(power[i, j])
    peak_to_median_db = 10 * np.log10(peak / max(float(np.median(power)), 1e-15))
    return float(ranges[j]), float(velocity[i]), peak, peak_to_median_db


def main():
    """Print the comparison and report all fixed-reference checks for seed 1."""
    parser = argparse.ArgumentParser(description="Compare slow-time mean subtraction in synthetic scenes.")
    parser.add_argument("--seed", type=int, default=1, help="simulation seed (default: 1)")
    args = parser.parse_args()
    if args.seed < 0:
        parser.error("--seed must be non-negative")

    rows = {(s, r): peak_row(s, r, seed=args.seed) for s in SCENES for r in REMOVE_OPTIONS}

    print("Compare DC removal on synthetic range-Doppler maps")
    print("=" * 82)
    print("Given: occupancy.py config (60 GHz, 1 GHz sweep, 64 chirps, PRI 150 us)")
    print(f"       seed = {args.seed}; DC removal = slow-time mean subtraction before window + FFT2")
    print()
    print(f"{'Scene':>9} | {'remove DC':>10} | {'range (m)':>10} | {'velocity (m/s)':>15} | "
          f"{'power':>10} | {'peak/median (dB)':>17}")
    print("-" * 82)
    for scene in SCENES:
        for remove in REMOVE_OPTIONS:
            r_m, v_ms, power, ratio_db = rows[(scene, remove)]
            print(f"{scene:>9} | {str(remove):>10} | {r_m:10.4f} | {v_ms:15.4f} | "
                  f"{power:10.4f} | {ratio_db:17.2f}")
    print()

    failed = False
    if args.seed == 1:
        walking_false, walking_true = rows[("walking", False)], rows[("walking", True)]
        clutter_false, clutter_true = rows[("clutter", False)], rows[("clutter", True)]
        tests = (
            ("TEST A", "walking scene matches the reference peak",
             np.isclose(walking_false[0], 2.0985, atol=1e-3)
             and np.isclose(walking_false[1], 1.3012, atol=1e-3)
             and np.isclose(walking_false[2], 0.5203, atol=1e-3)),
            ("TEST B", "moving peak remains essentially unchanged after DC removal",
             np.isclose(walking_false[0], walking_true[0])
             and np.isclose(walking_false[1], walking_true[1])
             and np.isclose(walking_false[2], walking_true[2], atol=1e-3)),
            ("TEST C", "static clutter matches the reference peak before DC removal",
             np.isclose(clutter_false[0], 1.1992, atol=1e-3)
             and np.isclose(clutter_false[1], 0.0, atol=1e-6)
             and np.isclose(clutter_false[2], 0.5054, atol=1e-3)),
            ("TEST D", "DC-removed clutter map matches the reference noise peak",
             np.isclose(clutter_true[0], 9.8932, atol=1e-3)
             and np.isclose(clutter_true[1], -5.2047, atol=1e-3)
             and np.isclose(clutter_true[2], 0.0013, atol=1e-4)
             and clutter_true[3] < 12.0 and walking_true[3] > 55.0),
            ("COMBINED GUARD", "moving peak is much stronger than the remaining clutter-map peak",
             walking_false[2] > 350 * clutter_true[2] and clutter_false[1] == 0.0),
        )
        for label, description, passed in tests:
            print(f"{label} {'PASS' if passed else 'FAIL'}: {description}.")
        passed_count = sum(bool(passed) for _, _, passed in tests)
        print(f"Summary: {passed_count}/{len(tests)} checks passed.")
        failed = passed_count != len(tests)
    else:
        print("Reference checks skipped: expected values apply only to seed 1.")

    print()
    print("INFERENCE WARNING: the strongest cell alone does not establish occupancy;")
    print("check absolute power, local background and persistence.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

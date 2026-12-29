"""
Compare DC removal on synthetic range-Doppler maps (Block 6 companion)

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

from occupancy import simulate, range_doppler
import numpy as np

SCENES = ("walking", "clutter")
REMOVE_OPTIONS = (False, True)


def peak_row(scene, remove_dc):
    """Return (range_m, velocity_m_s, power, peak_to_median_db) of strongest cell."""
    x = simulate(scene)
    if remove_dc:
        # Subtract mean across slow time (axis 0 = chirps), per fast-time bin.
        x = x - x.mean(axis=0, keepdims=True)
    power, ranges, velocity = range_doppler(x)
    i, j = np.unravel_index(power.argmax(), power.shape)
    peak = float(power[i, j])
    peak_to_median_db = 10 * np.log10(peak / max(float(np.median(power)), 1e-15))
    return float(ranges[j]), float(velocity[i]), peak, peak_to_median_db


rows = {(s, r): peak_row(s, r) for s in SCENES for r in REMOVE_OPTIONS}

print("Compare DC removal on synthetic range-Doppler maps")
print("=" * 82)
print("Given: occupancy.py config (60 GHz, 1 GHz sweep, 64 chirps, PRI 150 us)")
print("       DC removal = subtract slow-time mean (axis 0) before window + FFT2")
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

walking_false, walking_true = rows[("walking", False)], rows[("walking", True)]
clutter_false, clutter_true = rows[("clutter", False)], rows[("clutter", True)]

assert np.isclose(walking_false[0], 2.0985, atol=1e-3)
assert np.isclose(walking_false[1], 1.3012, atol=1e-3)
assert np.isclose(walking_false[2], 0.5203, atol=1e-3)
print("TEST A PASS: walking scene peaks at ~2.10 m, +1.30 m/s, power ~0.5203.")

assert np.isclose(walking_false[0], walking_true[0]) and np.isclose(walking_false[1], walking_true[1])
assert np.isclose(walking_false[2], walking_true[2], atol=1e-3)
print("TEST B PASS: slow-time DC removal leaves the moving target essentially unchanged (<0.01% power shift).")

assert np.isclose(clutter_false[0], 1.1992, atol=1e-3)
assert np.isclose(clutter_false[1], 0.0, atol=1e-6)
assert np.isclose(clutter_false[2], 0.5054, atol=1e-3)
print("TEST C PASS: without DC removal, static clutter dominates at ~1.20 m, 0 m/s.")

assert np.isclose(clutter_true[0], 9.8932, atol=1e-3)
assert np.isclose(clutter_true[1], -5.2047, atol=1e-3)
assert np.isclose(clutter_true[2], 0.0013, atol=1e-4)
assert clutter_true[3] < 12.0 and walking_true[3] > 55.0
print("TEST D PASS: after DC removal, clutter peak is a ~0.0013 noise bin (~11 dB/median).")

# Compact combined guard (mirrors the original peak-report assertions).
assert walking_false[2] > 350 * clutter_true[2] and clutter_false[1] == 0.0
print("COMBINED GUARD PASS: moving peak survives, static peak is removed, noise peak remains.")

print()
print("INFERENCE WARNING: the strongest cell in the DC-removed clutter map is")
print("not a person; check absolute power, local background and persistence.")

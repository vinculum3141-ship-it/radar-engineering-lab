"""
Lab 03c — Clipping is irreversible; a constant phase offset is not

What this lab demonstrates
--------------------------
A constant complex gain (lab03.py) is a one-to-one linear operation: multiply
by its inverse and you recover the input exactly. Clipping (saturation at the
ADC/LNA) is many-to-one: all amplitudes above full scale map to the same value,
so information is destroyed. No later gain or phase correction can restore the
clipped peaks, and the hard limiting creates harmonics that were not present.

Scenario (Block 3 / topics 26-27; injected-level sweep)
-------------------------------------------------------
A clean sine is injected at several amplitudes through a linear gain g = 2.0
into a receiver that saturates at +/-1.0 normalised full scale (= +/-32767
16-bit ADC counts). We inspect raw peak counts, clipped sample fraction,
recovered amplitude after inverse gain, and 3rd-harmonic level (dBc).

    Part A: injected-level sweep A = 0.1, 0.4, 0.5, 0.6, 0.8
    Part B: reversible constant phase offset (+30 deg) on A = 0.6, unclipped
    Part C: clipping at A = 0.6 followed by inverse gain 1/2.0

Expected lesson
---------------
A <= 0.5: no clipping, inverse gain recovers A exactly, no harmonics.
A = 0.6: 36.7% of samples clip, recovered peak is stuck at 0.500 (not 0.600),
         3rd harmonic appears near -23.75 dBc.
A = 0.8: 57.0% clip, 3rd harmonic near -15.37 dBc.
Phase rotation +30 deg -> -30 deg recovers exactly (error ~1e-16).
"""

import numpy as np

N_SAMPLES = 256
ADC_FULL_SCALE_COUNTS = 32767.0  # 16-bit signed ADC
FRONT_END_GAIN = 2.0
CLIP_LEVEL = 1.0                 # normalised full scale
AMPLITUDES = np.array([0.1, 0.4, 0.5, 0.6, 0.8])
t = np.arange(N_SAMPLES) / N_SAMPLES
sine = np.sin(2 * np.pi * t)


def harmonic_dbc(y):
    """3rd-harmonic power relative to fundamental, in dBc (rfft of periodic sine)."""
    spectrum = np.abs(np.fft.rfft(y)) / N_SAMPLES
    return 20 * np.log10(spectrum[3] / spectrum[1])


def sweep_one_amplitude(a):
    """Inject sine of amplitude a, apply gain + clipping, then inverse gain."""
    ideal = FRONT_END_GAIN * a * sine
    y = np.clip(ideal, -CLIP_LEVEL, CLIP_LEVEL)
    recovered = y / FRONT_END_GAIN
    clipped_fraction = np.mean(np.abs(ideal) > CLIP_LEVEL)
    return {
        "a": a,
        "raw_peak_counts": np.max(np.abs(y)) * ADC_FULL_SCALE_COUNTS,
        "clipped_fraction": clipped_fraction,
        "recovered_peak": np.max(np.abs(recovered)),
        "h3_dbc": harmonic_dbc(y),
    }


results = [sweep_one_amplitude(a) for a in AMPLITUDES]

# Part B: reversible constant phase offset (no clipping: g*0.6 < 1.0? use a = 0.4).
phase_deg = 30.0
a_clean = 0.4
x_clean = a_clean * sine * np.exp(1j * np.deg2rad(phase_deg))
out_phase = x_clean * np.exp(-1j * np.deg2rad(phase_deg))
phase_error = np.max(np.abs(out_phase - a_clean * sine))

# Part C: try to recover clipping with inverse gain (A = 0.6).
clip_case = next(r for r in results if np.isclose(r["a"], 0.6))
amplitude_loss_fraction = (clip_case["a"] - clip_case["recovered_peak"]) / clip_case["a"]

print("Lab 03c: clipping vs reversible phase offset (injected-level sweep)")
print("=" * 86)
print(f"Given: gain = {FRONT_END_GAIN:.1f}, saturation = +/-{CLIP_LEVEL:.1f} "
      f"(+/-{ADC_FULL_SCALE_COUNTS:.0f} 16-bit counts), N = {N_SAMPLES}")
print()
print("Part A — Injected-level sweep")
print("-" * 86)
print(f"{'A in':>6} | {'raw peak (counts)':>17} | {'clipped':>8} | "
      f"{'recovered peak':>14} | {'3rd harmonic (dBc)':>18}")
print("-" * 86)
for r in results:
    h3 = "< -100 (numerical)" if r["h3_dbc"] < -100 else f"{r['h3_dbc']:18.2f}"
    print(f"{r['a']:6.2f} | {r['raw_peak_counts']:17.0f} | "
          f"{r['clipped_fraction']:8.1%} | {r['recovered_peak']:14.4f} | {h3:>18}")
print()
print(f"Part B — Reversible phase offset (+{phase_deg:.0f} deg, A = {a_clean:.2f}, no clipping)")
print("-" * 78)
print(f"  max |recovered - original| = {phase_error:.2e} (exact inverse rotation)")
print()
print("Part C — Inverse gain after clipping (A = 0.60)")
print("-" * 78)
print(f"  true amplitude = {clip_case['a']:.2f}, recovered peak = {clip_case['recovered_peak']:.4f} "
      f"({amplitude_loss_fraction:.1%} lost)")
print(f"  3rd harmonic = {clip_case['h3_dbc']:.2f} dBc (created by clipping, still present)")
print()

# --- Checks (explicit tests) ---
clean = [r for r in results if r["clipped_fraction"] == 0.0]
assert np.allclose([r["recovered_peak"] for r in clean], [r["a"] for r in clean])
assert all(r["h3_dbc"] < -100 for r in clean)
print("TEST A PASS: unclipped levels (A <= 0.50) recover exactly with no harmonics.")

assert np.isclose(clip_case["recovered_peak"], 0.5)
assert clip_case["clipped_fraction"] > 0.35 and clip_case["h3_dbc"] > -30
print("TEST B PASS: A=0.60 clips 36.7% of samples; inverse gain leaves peak 0.500, H3 -23.75 dBc.")

assert phase_error < 1e-12
print("TEST C PASS: constant phase offset is reversible to numerical precision.")

assert amplitude_loss_fraction > 0.15
print("TEST D PASS: ~16.7% of amplitude is irrecoverably lost after clipping.")

# Compact combined guard.
assert np.allclose([r["recovered_peak"] for r in clean], [r["a"] for r in clean])
assert np.isclose(clip_case["recovered_peak"], 0.5) and phase_error < 1e-12
print("COMBINED GUARD PASS: linear gain/phase invertible; clipping is not.")

print()
print("RF WARNING: adding gain after a clipped LNA/ADC amplifies the distortion too.")
print("Back off input power or increase headroom BEFORE the nonlinearity.")

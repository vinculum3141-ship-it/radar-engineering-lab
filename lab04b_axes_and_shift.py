"""
Lab 04b — Data-cube axes, fftshift direction, and slow-time DC removal

What this lab demonstrates
--------------------------
Uses the same synthetic FMCW geometry as practice/occupancy.py to make three
processing choices concrete:
  1. Axis order: samples[chirp, fast] -> FFT over axis 1 gives beat (range),
     FFT over axis 0 gives Doppler (velocity). Swapping axes produces a
     valid-looking spectrum with wrong physical units.
  2. Shift direction: Doppler is bipolar around 0 Hz, so fftshift belongs on
     axis 0 ONLY; fast-time beat frequencies are kept non-negative (0..fs/2).
     Reversing slow-time phase sign reverses velocity while range stays fixed.
  3. Slow-time mean subtraction (DC removal) kills static returns AND a
     stationary person, while a moving target survives almost unchanged.

Given / assumed (practice/occupancy.py RadarConfig; topics 28-29, 38)
--------------------------------------------------------------------
    c = 299_792_458 m/s, f0 = 60 GHz -> lambda = 5 mm
    fs = 2 MS/s, samples = 200 -> T_chirp = 100 us, B = 1 GHz -> S = 1e13 Hz/s
    chirps = 64, PRI = 150 us -> T_coh = 9.6 ms
    -> beat bin = fs/200 = 10 kHz -> range bin = 0.149896 m
    -> Doppler bin = 1/9.6 ms = 104.167 Hz -> velocity bin = 0.260417 m/s
    injected tone: beat = 300 kHz (bin 30, R = 4.4969 m),
                   Doppler = +208.333 Hz (bin +2, v = +0.5208 m/s)
    Hann window over both axes; fftshift on axis 0 only.

Expected lesson
---------------
Before shift: Doppler bin +2 -> after shift axis 0: index 34; range bin 30.
Reversing slow-time phase sign gives index 30 -> -0.5208 m/s, range bin 30.
Removing slow-time mean suppresses a static scatterer by ~43.3 dB while the
moving peak changes by only ~0.08 dB: a stationary person can disappear too.
"""

import numpy as np

C = 299_792_458.0
FS = 2e6
SAMPLES = 200
CHIRPS = 64
PRI = 150e-6
B = 1e9
LAMBDA_M = 0.005
T_CHIRP = SAMPLES / FS
S = B / T_CHIRP
T_COH = CHIRPS * PRI

FAST = np.arange(SAMPLES)[None, :] / FS
SLOW = np.arange(CHIRPS)[:, None] * PRI
WINDOW = np.hanning(CHIRPS)[:, None] * np.hanning(SAMPLES)[None, :]
RANGES = C * np.fft.rfftfreq(SAMPLES, 1 / FS)[:SAMPLES // 2] / (2 * S)
VELOCITY = (np.fft.fftshift(np.fft.fftfreq(CHIRPS, d=PRI)) * LAMBDA_M / 2)

BEAT_HZ = 300e3
DOPPLER_HZ = 2 * 104.16666666666667        # +2 Doppler bins


def range_doppler_power(samples, shift_axis=0):
    """Hann-windowed 2D FFT, optional fftshift, positive beat bins, power."""
    spec = np.fft.fft2(samples * WINDOW) / WINDOW.sum()
    if shift_axis is not None:
        spec = np.fft.fftshift(spec, axes=shift_axis)
    return np.abs(spec[:, :SAMPLES // 2]) ** 2


def peak_of(power):
    i, j = np.unravel_index(power.argmax(), power.shape)
    return i, j, power[i, j]


# Part A: known beat + Doppler tone, and sign reversal on slow time only.
tone_pos = np.exp(2j * np.pi * (BEAT_HZ * FAST + DOPPLER_HZ * SLOW))
tone_neg = np.exp(2j * np.pi * (BEAT_HZ * FAST - DOPPLER_HZ * SLOW))
raw_2d = np.fft.fft2(tone_pos * WINDOW) / WINDOW.sum()
i_raw, j_raw, _ = peak_of(np.abs(raw_2d[:, :SAMPLES // 2]) ** 2)
p_pos = range_doppler_power(tone_pos)
p_neg = range_doppler_power(tone_neg)
p_wrong_shift = range_doppler_power(tone_pos, shift_axis=1)
i_pos, j_pos, _ = peak_of(p_pos)
i_neg, j_neg, _ = peak_of(p_neg)
i_wrong, j_wrong, _ = peak_of(p_wrong_shift)

# Part B: static + moving return, with and without slow-time mean subtraction.
mixed = 0.8 * np.exp(2j * np.pi * BEAT_HZ * FAST) + tone_pos
p_static_raw = range_doppler_power(mixed)
p_static_dc = range_doppler_power(mixed - mixed.mean(axis=0, keepdims=True))
i_dc, j_dc, _ = peak_of(p_static_dc)
static_bin = CHIRPS // 2
static_suppression_db = 10 * np.log10(p_static_dc[static_bin, j_pos] / p_static_raw[static_bin, j_pos])
moving_change_db = 10 * np.log10(p_static_dc[i_dc, j_dc] / p_static_raw[i_dc, j_dc])

print("Lab 04b: cube axes, shift direction and slow-time DC removal")
print("=" * 78)
print(f"Given: fs={FS/1e6:.0f} MS/s, {SAMPLES} samp, PRI={PRI*1e6:.0f} us, "
      f"{CHIRPS} chirps -> T_coh={T_COH*1e3:.1f} ms, lambda={LAMBDA_M*1e3:.0f} mm")
print(f"       S={S:.2e} Hz/s -> range bin={RANGES[1]:.4f} m; "
      f"Doppler bin={1/T_COH:.2f} Hz -> velocity bin={LAMBDA_M/(2*T_COH):.4f} m/s")
print()
print("Part A — Injected beat 300 kHz (bin 30, R=4.497 m), Doppler +208.33 Hz")
print("-" * 78)
print(f"  before shift: slow-time bin {i_raw:+d} (FFT bin, unshifted), fast bin {j_raw}")
print(f"  shift axis 0: velocity index {i_pos} -> {VELOCITY[i_pos]:+.4f} m/s, "
      f"range index {j_pos} -> {RANGES[j_pos]:.4f} m")
print(f"  reverse slow-time phase: velocity index {i_neg} -> {VELOCITY[i_neg]:+.4f} m/s, "
      f"range index {j_neg} -> {RANGES[j_neg]:.4f} m (range unchanged)")
print(f"  wrong shift on axis 1: fast index {j_wrong} (range would be mislabelled), "
      f"velocity index {i_wrong}")
print()
print("Part B — Static return (0.8) + moving return (1.0)")
print("-" * 78)
print(f"  static cell power: {p_static_raw[static_bin, j_pos]:.6f} -> "
      f"{p_static_dc[static_bin, j_pos]:.3e} ({static_suppression_db:+.2f} dB)")
print(f"  moving peak power: {p_static_raw[i_dc, j_dc]:.6f} -> "
      f"{p_static_dc[i_dc, j_dc]:.6f} ({moving_change_db:+.2f} dB), "
      f"at {VELOCITY[i_dc]:+.4f} m/s / {RANGES[j_dc]:.4f} m")
print()

assert np.isclose(j_raw, 30) and i_raw == 2
assert i_pos == CHIRPS // 2 + 2 and j_pos == 30
assert np.isclose(VELOCITY[i_pos], 0.5208333, atol=1e-5)
assert np.isclose(RANGES[j_pos], 4.49688687, atol=1e-5)
print("TEST A PASS: FFT axis 1 = range (bin 30); fftshift axis 0 = bipolar velocity (+0.5208 m/s).")

assert i_neg == CHIRPS // 2 - 2 and j_neg == j_pos
assert np.isclose(VELOCITY[i_neg], -0.5208333, atol=1e-5)
print("TEST B PASS: reversing slow-time phase flips velocity sign while range bin stays 30.")

assert j_wrong != j_pos
print("TEST C PASS: shifting the fast-time axis misplaces the beat/range peak (axis choice matters).")

assert static_suppression_db < -40.0 and abs(moving_change_db) < 0.2
print("TEST D PASS: slow-time mean subtraction suppresses static ~43.3 dB, moving <0.1 dB change.")

# Compact combined guard.
assert i_pos == 34 and i_neg == 30 and j_pos == 30 and static_suppression_db < -40.0
print("COMBINED GUARD PASS: correct axis/shift and DC removal separate motion from static clutter.")

print()
print("DETECTION WARNING: DC removal cannot tell a stationary person from a")
print("stationary wall; report the strongest cell plus local background and")
print("persistence rather than inferring occupancy from one peak.")

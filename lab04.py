"""
Lab 04 — Reorder a radar data cube and inspect an FFT bin

What this lab demonstrates
--------------------------
A radar data cube carries several axes (receiver, sweep/chirp, fast-time
sample, ...). The order of those axes decides which axis an FFT operates on.
Here every receiver and sweep contains the SAME complex tone with exactly
7 cycles across 64 fast-time samples, so after transposing fast-time to axis 0
and taking np.fft.fft(..., axis=0), every (receiver, sweep) spectrum peaks in
bin 7 with amplitude 1.0.

Scenario (Block 6 / manual topics 28-29, Lab 4)
-----------------------------------------------
    Raw array shape: [receiver=3, sweep=8, fast_time=64]
    Transposed cube shape: [fast_time=64, receiver=3, sweep=8]
    Tone: exp(2j*pi*7*n/64), n = 0..63 -> exactly 7 integer cycles in 64 samples
    FFT length 64, divide by 64 (coherent-gain normalisation for unit amplitude)

What this script computes
-------------------------
1. Cube axis reorder and FFT along the fast-time axis.
2. Peak bin per (receiver, sweep) vector and the amplitude in bin 7.

Expected lesson
---------------
    Shape (64, 3, 8) Peak indices [7]
    Peak amplitude 1.0
Integer-cycle tones land in a single FFT bin (no leakage); reordering axes
without changing the data changes which physical axis the FFT interprets.
See lab04a for the 7.4-cycle leakage and Hann-window counterpart.
"""

import numpy as np

N_FAST = 64
N_RX = 3
N_SWEEP = 8
CYCLES = 7

# n indexes fast time; exp(2j*pi*CYCLES*n/N_FAST) is a unit-amplitude complex
# tone completing CYCLES full revolutions over N_FAST samples.
n = np.arange(N_FAST)
raw = np.ones((N_RX, N_SWEEP, 1)) * np.exp(2j * np.pi * CYCLES * n / N_FAST)
# Broadcasting the (64,) tone against (3, 8, 1) replicates it on every
# receiver/sweep; transpose (2, 0, 1) moves fast time from axis 2 to axis 0.
cube = raw.transpose(2, 0, 1)
# np.fft.fft along axis 0 transforms each of the 3*8 fast-time vectors;
# dividing by N_FAST gives unit peak amplitude for an exact-bin complex tone.
spec = np.fft.fft(cube, axis=0) / N_FAST
peak_bins = np.unique(np.abs(spec).argmax(axis=0))
peak_amplitude = float(np.abs(spec[CYCLES, 0, 0]))

# --- Report (human-readable) ---
print("Lab 04: data-cube axes and FFT bin alignment")
print("=" * 70)
print(f"Given: raw [rx, sweep, fast_time] = ({N_RX}, {N_SWEEP}, {N_FAST}); "
      f"tone = {CYCLES} cycles / {N_FAST} samples")
print(f"       transpose (2,0,1) -> cube [fast_time, rx, sweep] = {cube.shape}")
print(f"       np.fft.fft(axis=0)/{N_FAST}: bin spacing = fs/{N_FAST}, "
      f"tone bin = {CYCLES} (exact integer cycle)")
print()
print(f"Shape {cube.shape} Peak indices {peak_bins}")
print(f"Peak amplitude {peak_amplitude:.3f}")
print(f"All {N_RX * N_SWEEP} (receiver, sweep) spectra peak in bin {CYCLES}; "
      f"|spec[{CYCLES}]| min = {np.abs(spec[CYCLES]).min():.3f}, "
      f"max = {np.abs(spec[CYCLES]).max():.3f}")
print()

# --- Checks (explicit tests; asserts are silent on success) ---
assert cube.shape == (64, 3, 8)
assert np.array_equal(peak_bins, [7])
assert np.isclose(peak_amplitude, 1.0)
print("TEST A PASS: transposed cube has shape (64, 3, 8) = [fast_time, rx, sweep].")
print("TEST B PASS: every receiver/sweep spectrum peaks in exactly bin 7.")
print("TEST C PASS: exact-bin unit-amplitude complex tone gives peak amplitude 1.000.")

# Compact combined assert guard (kept from the original lab).
assert cube.shape == (64, 3, 8) and np.allclose(spec[7], 1)
print("COMBINED GUARD PASS: cube.shape == (64,3,8) and np.allclose(spec[7], 1).")

print()
print("AXIS WARNING: transposing changes which physical dimension the FFT sees;")
print("a non-integer number of cycles (e.g. 7.4) spreads energy into other bins")
print("(lab04a_fft_leakage_window.py).")

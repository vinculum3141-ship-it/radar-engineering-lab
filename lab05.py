"""
Lab 05 — From delay to range: pulsed matched filter and FMCW beat

What this lab demonstrates
--------------------------
Two standard radar ways to measure the SAME 15 m range:
  1. Pulsed LFM + matched filter: correlate the delayed echo with a time-
     reversed complex conjugate of the transmitted pulse; the correlation peak
     lag gives round-trip delay `tau`, then `R = c*tau/2`.
  2. FMCW dechirp: mix TX and delayed RX sweeps; for a stationary target the
     beat frequency is `fb = S*tau`, so `R = c*fb/(2*S)`.

Both recover 15 m BY CONSTRUCTION in a noise-free simulation. That does NOT
mean they have the same resolution, ambiguity, noise or Doppler behaviour.

Scenario (Block 4 / topics 13-15, 33-37; continues the cart-in-aisle scenario)
---------------------------------------------------------------------------
A stationary reflector sits at R = 15 m -> round-trip delay
    tau = 2R/c = 2*15/3e8 = 100 ns.

Given / assumed:
    Part A (pulsed LFM):  fs = 100 MHz, N = 200 samples -> T_p = 2 us
        tx = exp(j*pi*S*t^2) with S = 10e12 Hz/s -> B = S*T_p = 20 MHz,
        nominal range resolution c/(2B) = 7.5 m
        echo delayed by 10 samples = 100 ns
    Part B (FMCW-like):  slope S = 2e12 Hz/s, beat fs = 1 MHz, K = 50 samples
        beat tone 200 kHz -> FFT bin spacing 20 kHz -> range bin 1.5 m

What this script computes
-------------------------
1. Matched-filter peak lag -> tau -> range.
2. FFT peak beat frequency -> tau -> range.

Expected lesson
---------------
    Lag and beat (Hz) 10 200000
    Ranges (m) [15. 15.]
Same answer, different measurement mechanisms and different limitations.
"""

import numpy as np

c = 3e8

# --- Part A: pulsed LFM + matched filter ---
fs = 100e6                      # complex sample rate, Hz
N = 200                         # pulse length in samples -> T_p = 2 us
t = np.arange(N) / fs
S_pulse = 10e12                 # chirp slope df/dt, Hz/s
tx = np.exp(1j * np.pi * S_pulse * t**2)  # phase = pi*S*t^2 = 2*pi*integral(f dt)
rx = np.pad(tx, (10, 25))       # 10-sample (100 ns) delay, then 25 tail zeros
# Matched filter impulse response = time-reversed complex conjugate of tx.
# Full convolution peak occurs at delay_samples + len(tx) - 1.
y = np.convolve(rx, tx[::-1].conj())
lag = abs(y).argmax() - len(tx) + 1
tau_pulsed = lag / fs
range_pulsed = c * tau_pulsed / 2

# --- Part B: FMCW beat frequency ---
S_fmcw, fb_fs = 2e12, 1e6       # chirp slope, Hz/s; beat sample rate, Hz
K = 50                          # FFT length -> bin spacing = 1e6/50 = 20 kHz
beat = np.exp(2j * np.pi * 200e3 * np.arange(K) / fb_fs)
f = np.fft.fftfreq(K, 1 / fb_fs)[abs(np.fft.fft(beat)).argmax()]
tau_fmcw = f / S_fmcw
range_fmcw = c * f / (2 * S_fmcw)

ranges = np.array([range_pulsed, range_fmcw])

# --- Report (human-readable) ---
print("Lab 05: pulsed matched filter vs FMCW beat (same 15 m reflector)")
print("=" * 74)
print("Given: R = 15 m -> tau = 2R/c = 100 ns; c = 3e8 m/s")
print()
print("Part A — Pulsed LFM + matched filter")
print("-" * 40)
print(f"  fs = {fs/1e6:.0f} MHz, N = {N} -> T_p = {N/fs*1e6:.1f} us")
print(f"  slope S = {S_pulse/1e12:.0f}e12 Hz/s -> B = S*T_p = {S_pulse*N/fs/1e6:.0f} MHz, "
      f"c/(2B) = {c/(2*S_pulse*N/fs):.2f} m")
print(f"  matched-filter lag = {lag} samples -> tau = {tau_pulsed*1e9:.0f} ns -> R = {range_pulsed:.3f} m")
print()
print("Part B — FMCW beat frequency")
print("-" * 40)
print(f"  slope S = {S_fmcw/1e12:.0f}e12 Hz/s, beat fs = {fb_fs/1e6:.0f} MHz, K = {K}")
print(f"  FFT bin spacing = {fb_fs/K/1e3:.0f} kHz -> range bin = {c/(2*S_fmcw)*(fb_fs/K):.2f} m")
print(f"  beat peak = {f:.0f} Hz -> tau = fb/S = {tau_fmcw*1e9:.0f} ns -> R = {range_fmcw:.3f} m")
print()

# --- Checks (explicit tests; asserts are silent on success, so we also print PASS) ---
assert lag == 10 and np.isclose(tau_pulsed, 100e-9)
assert np.isclose(range_pulsed, 15.0)
print("TEST A PASS: matched filter finds lag 10 = 100 ns -> 15.000 m.")

assert np.isclose(f, 200e3) and np.isclose(tau_fmcw, 100e-9)
assert np.isclose(range_fmcw, 15.0)
print("TEST B PASS: FMCW FFT finds 200 kHz -> 100 ns -> 15.000 m.")

assert np.isclose(range_pulsed, range_fmcw)
print("TEST C PASS: both mechanisms agree on 15 m under these noise-free assumptions.")

# Compact combined assert guard (kept from the original lab).
assert np.allclose(ranges, 15)
print("COMBINED TEST PASS: ranges = [15. 15.] m.")

print()
print("LIMITS: agreeing on one clean target does NOT prove equal resolution")
print("(7.5 m pulsed vs 1.5 m FMCW bin here), noise robustness, Doppler immunity,")
print("near-range blanking or unambiguous range. See lab05a/b/c.")

"""
Lab 05d — FMCW worked example: beat bin, slope error, Doppler and ambiguity

What this lab demonstrates
--------------------------
Block 5 (manual topics 38-40) quantifies the FMCW range/velocity chain that
lab05.py only sketched:
  Part A: a stationary delayed chirp gives a constant beat tone fb = S*tau;
          find its FFT bin and the range/velocity bin widths.
  Part B: slope error scales the range axis (state WHICH slope is wrong).
  Part C: radial motion adds fD = 2v/lambda to the beat; up/down chirps
          separate delay and Doppler, and coherent duration sets dv.
  Part D: finite sampling creates Doppler and pulsed-range ambiguities;
          a +600 Hz tone sampled at 1 kHz aliases to -400 Hz.

Given / assumed (manual topics 15, 38-40 and START-HERE.md Day 1 Block 5)
------------------------------------------------------------------------
    c = 3e8 m/s, sweep B = 300 MHz in T = 80 us -> S = B/T = 3.75e12 Hz/s
    static reflector R = 12 m -> tau = 2R/c = 80 ns -> fb = S*tau = 300 kHz
    beat sampling fs = 1.6 MS/s, N = 128 -> bin spacing 12.5 kHz, bin 24
    lambda = 5 mm (60 GHz) for the Doppler/ambiguity parts
    coherent dwell 64 chirps x 150 us = 9.6 ms (matches practice/occupancy.py)

Expected lesson
---------------
Bin 24 = 300 kHz = 12.000 m; range bin 0.500 m; max unaliased beat range 32 m.
1% slope error -> ~1% range error (±0.12 m here, sign depends on which slope).
v = 1 m/s -> fD = 400 Hz -> 0.016 m range bias at S = 3.75e12 Hz/s;
up/down beats 299.6/300.4 kHz recover R = 12.000 m and |v| = 1.000 m/s.
Velocity bin = lambda/(2*T_coh) = 0.2604 m/s; +600 Hz at 1 kHz sampling
appears as -400 Hz (+1.5 m/s -> -1.0 m/s); pulsed PRI = 100 us -> 15 km.
"""

import numpy as np

c = 3e8
B = 300e6
T = 80e-6
S = B / T
R_TRUE = 12.0
FS_BEAT = 1.6e6
N = 128
LAMBDA_M = 0.005

# --- Part A: stationary beat tone and FFT bin ---
tau = 2 * R_TRUE / c
fb = S * tau
samples = np.exp(2j * np.pi * fb * np.arange(N) / FS_BEAT)
bin_spacing = FS_BEAT / N
k = abs(np.fft.fft(samples)).argmax()
fb_meas = k * bin_spacing
r_meas = c * fb_meas / (2 * S)
range_bin = c * bin_spacing / (2 * S)
r_max = c * (FS_BEAT / 2) / (2 * S)

# --- Part B: slope error sensitivity ---
# Case 1: physical sweep really is 1% steeper than the nominal S used in the
# estimator -> beat is 1% higher -> estimated range is 1% HIGH (12.12 m).
S_actual_high = 1.01 * S
fb_high = S_actual_high * tau
r_est_actual_high = c * fb_high / (2 * S)
# Case 2: physical sweep is nominal, but the estimator assumes S 1% too high
# -> dividing by a 1% larger slope makes range 1% LOW (11.8812 m).
r_est_assumed_high = c * fb / (2 * (1.01 * S))

# --- Part C: Doppler and coherent velocity resolution ---
v = 1.0
fd = 2 * v / LAMBDA_M
bias_doppler = c * fd / (2 * S)
f_up, f_down = fb - fd, fb + fd
fb_avg = (f_up + f_down) / 2
fd_est = (f_down - f_up) / 2
r_corrected = c * fb_avg / (2 * S)
v_est = fd_est * LAMBDA_M / 2
t_coh = 64 * 150e-6
df_slow = 1 / t_coh
dv = LAMBDA_M / (2 * t_coh)
dv_topic39_25ms = LAMBDA_M / (2 * 0.025)
dv_topic39_50ms = LAMBDA_M / (2 * 0.050)

# --- Part D: ambiguity ---
f_doppler_true, fs_doppler = 600.0, 1e3
f_doppler_alias = ((f_doppler_true + fs_doppler / 2) % fs_doppler) - fs_doppler / 2
v_true_amb, v_alias_amb = f_doppler_true * LAMBDA_M / 2, f_doppler_alias * LAMBDA_M / 2
r_unamb_100us = c * 100e-6 / 2
r_unamb_150us = c * 150e-6 / 2

print("Lab 05d: FMCW beat bin, slope error, Doppler and ambiguity")
print("=" * 78)
print(f"Given: B = {B/1e6:.0f} MHz, T = {T*1e6:.0f} us -> S = {S/1e12:.2f}e12 Hz/s, "
      f"lambda = {LAMBDA_M*1e3:.0f} mm")
print()
print("Part A — Stationary 12 m reflector")
print("-" * 44)
print(f"  tau = 2R/c = {tau*1e9:.0f} ns -> fb = S*tau = {fb/1e3:.1f} kHz")
print(f"  fs = {FS_BEAT/1e6:.1f} MS/s, N = {N} -> bin spacing = {bin_spacing/1e3:.2f} kHz, "
      f"peak bin = {k}")
print(f"  FFT -> {fb_meas/1e3:.1f} kHz -> R = {r_meas:.3f} m; "
      f"range bin = {range_bin:.3f} m; max beat range = {r_max:.1f} m")
print()
print("Part B — Slope error scales the range axis")
print("-" * 44)
print(f"  true slope 1% high (S={S_actual_high/1e12:.3f}e12), nominal assumed -> "
      f"fb={fb_high/1e3:.1f} kHz, R_est = {r_est_actual_high:.4f} m (+{r_est_actual_high-R_TRUE:.4f} m)")
print(f"  nominal slope, estimator assumes 1% high -> R_est = {r_est_assumed_high:.4f} m "
      f"({r_est_assumed_high-R_TRUE:+.4f} m)")
print()
print("Part C — Moving target and velocity resolution")
print("-" * 44)
print(f"  v = {v:.1f} m/s -> fD = 2v/lambda = {fd:.1f} Hz -> delay-only range bias = "
      f"{bias_doppler:.3f} m")
print(f"  up/down beats {f_up/1e3:.1f}/{f_down/1e3:.1f} kHz -> avg {fb_avg/1e3:.1f} kHz "
      f"-> R = {r_corrected:.3f} m; half-diff {fd_est:.1f} Hz -> |v| = {v_est:.3f} m/s")
print(f"  T_coh = {t_coh*1e3:.1f} ms -> Doppler bin = {df_slow:.2f} Hz, "
      f"velocity bin = {dv:.4f} m/s")
print(f"  topic 39: 25 ms -> {dv_topic39_25ms:.2f} m/s; 50 ms -> {dv_topic39_50ms:.2f} m/s")
print()
print("Part D — Sampling ambiguities")
print("-" * 44)
print(f"  Doppler sampled at {fs_doppler/1e3:.0f} kHz: +{f_doppler_true:.0f} Hz -> "
      f"{f_doppler_alias:+.0f} Hz; at lambda={LAMBDA_M*1e3:.0f} mm: "
      f"{v_true_amb:+.2f} m/s -> {v_alias_amb:+.2f} m/s")
print(f"  pulsed PRI 100 us -> unambig R = c*PRI/2 = {r_unamb_100us/1e3:.0f} km; "
      f"PRI 150 us -> {r_unamb_150us/1e3:.1f} km")
print()

assert np.isclose(S, 3.75e12) and np.isclose(tau, 80e-9)
assert np.isclose(fb, 300e3) and k == 24 and np.isclose(r_meas, 12.0)
assert np.isclose(range_bin, 0.5) and np.isclose(r_max, 32.0)
print("TEST A PASS: 12 m -> 80 ns -> 300 kHz -> exact FFT bin 24; 0.5 m range bin, 32 m max.")

assert np.isclose(r_est_actual_high, 12.12) and np.isclose(r_est_assumed_high, 11.881188, atol=1e-5)
print("TEST B PASS: 1% slope error -> ~1% range error; sign depends on which slope is wrong.")

assert np.isclose(fd, 400.0) and np.isclose(bias_doppler, 0.016)
assert np.isclose(r_corrected, 12.0) and np.isclose(v_est, 1.0)
assert np.isclose(dv, 0.26041667, atol=1e-6) and np.isclose(dv_topic39_25ms, 0.10)
print("TEST C PASS: 1 m/s -> 400 Hz / 0.016 m bias; up/down recovers 12 m & 1 m/s; dv = 0.2604 m/s.")

assert np.isclose(f_doppler_alias, -400.0) and np.isclose(v_alias_amb, -1.0)
assert np.isclose(r_unamb_100us, 15e3)
print("TEST D PASS: +600 Hz aliases to -400 Hz; pulsed PRI 100 us -> 15 km unambiguous range.")

# Compact combined guard.
assert np.isclose(r_meas, 12.0) and np.isclose(r_corrected, 12.0) and k == 24 and f_doppler_alias == -400.0
print("COMBINED GUARD PASS: static beat, up/down separation and aliasing all agree.")

print()
print("LIMIT: these are ideal separable tones; real FMCW also has within-chirp")
print("Doppler coupling, range migration, finite sweep linearity and mixer sign conventions.")

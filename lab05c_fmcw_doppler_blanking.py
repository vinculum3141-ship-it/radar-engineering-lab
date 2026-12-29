"""
Lab 05c — FMCW Doppler bias and pulsed receiver blanking

What this lab demonstrates
--------------------------
Two practical limits that a clean 15 m result in lab05.py hides:
  1. FMCW beat frequency mixes delay and Doppler. A moving target adds
     fD = 2v/lambda to the beat, so interpreting fb = S*tau alone biases range
     by delta_R = c*fD/(2*S). Up/down chirps separate the two unknowns.
  2. A long pulse occupies c*T_p metres in space; while the receiver is blanked
     during transmission and recovery, echoes return partially or not at all.
     Matched filtering cannot compress energy that was never received.

Given / assumed:
    c = 3e8 m/s, f0 = 10 GHz -> lambda = 0.03 m
    FMCW slope S = 2e12 Hz/s, true stationary beat fb = 200 kHz -> R = 15 m
    Manual topic 15 illustrative Doppler fD = 2 kHz; cart v = 2 m/s -> 133.33 Hz
    Pulsed: T_p = 2 us (600 m in space), blanking = TX (2 us) + 1 us recovery

Expected lesson
---------------
fD = 2 kHz -> range bias 0.15 m; cart 133.33 Hz -> 0.01 m at S=2e12 (0.10 m
at S=2e11). Up/down beats 198/202 kHz average to 200 kHz -> true 15 m, and
their half-difference gives fD = 2 kHz. Pulsed earliest fully observable
leading edge = c*3 us/2 = 450 m; with T_p = 2 us and blanking = 3 us,
echo observable fraction = clip((tau + T_p - 3 us)/T_p, 0, 1):
0% at 15/150 m, 25% at 225 m, 50% at 300 m, 75% at 375 m, 100% >= 450 m.
"""

import numpy as np

c = 3e8
F0_HZ = 10e9
LAMBDA_M = c / F0_HZ
S = 2e12
FB_TRUE = 200e3


def fmcw_range(beat_hz, slope_hz_s):
    return c * beat_hz / (2 * slope_hz_s)


def doppler_hz(velocity_m_s, wavelength_m):
    return 2 * velocity_m_s / wavelength_m


def doppler_range_bias(f_d_hz, slope_hz_s):
    return c * f_d_hz / (2 * slope_hz_s)


def observable_fraction(range_m, pulse_s=2e-6, recovery_s=1e-6):
    """Fraction of the echo pulse [tau, tau+T_p] arriving after blanking ends.

    Blanking covers [0, pulse_s + recovery_s]; the echo of a point reflector
    spans [tau, tau + pulse_s]. Their overlap after blank_end, divided by T_p,
    is the received fraction of the transmitted pulse energy (idealised).
    """
    tau = 2 * range_m / c                 # leading-edge round-trip delay
    blank_end = pulse_s + recovery_s      # 3 us
    return float(np.clip((tau + pulse_s - blank_end) / pulse_s, 0.0, 1.0))


# --- Part A: stationary FMCW ---
tau_true = 2 * 15.0 / c
fb_calc = S * tau_true
r_stationary = fmcw_range(fb_calc, S)

# --- Part B: Doppler coupling ---
fd_manual = 2e3
bias_manual = doppler_range_bias(fd_manual, S)
fd_cart = doppler_hz(2.0, LAMBDA_M)
bias_cart_fast = doppler_range_bias(fd_cart, S)
bias_cart_slow = doppler_range_bias(fd_cart, S / 10)

# Sign convention: approaching target lowers up-chirp beat and raises down-chirp beat.
f_up, f_down = FB_TRUE - fd_manual, FB_TRUE + fd_manual
fb_avg = (f_up + f_down) / 2
fd_est = (f_down - f_up) / 2
r_corrected = fmcw_range(fb_avg, S)
v_est = fd_est * LAMBDA_M / 2

# --- Part C: pulsed blanking ---
ranges_pulsed = np.array([15.0, 150.0, 225.0, 300.0, 375.0, 450.0, 600.0])
obs = np.array([observable_fraction(r) for r in ranges_pulsed])
min_full_range = c * (2e-6 + 1e-6) / 2

print("Lab 05c: FMCW Doppler coupling and pulsed blanking")
print("=" * 74)
print(f"Given: c = {c:.0e} m/s, f0 = {F0_HZ/1e9:.0f} GHz -> lambda = {LAMBDA_M:.2f} m, "
      f"S = {S/1e12:.0f}e12 Hz/s")
print()
print("Part A — Stationary 15 m reflector")
print("-" * 40)
print(f"  tau = 2R/c = {tau_true*1e9:.0f} ns -> beat fb = S*tau = {fb_calc/1e3:.0f} kHz "
      f"-> R = {r_stationary:.3f} m")
print()
print("Part B — Moving target: delay and Doppler mix")
print("-" * 40)
print(f"  illustrative fD = {fd_manual/1e3:.0f} kHz -> range bias c*fD/(2S) = {bias_manual:.2f} m")
print(f"  cart 2 m/s -> fD = 2v/lambda = {fd_cart:.2f} Hz -> bias "
      f"{bias_cart_fast:.3f} m at S=2e12, {bias_cart_slow:.3f} m at S=2e11")
print(f"  up/down chirps: f_up = {f_up/1e3:.1f} kHz, f_down = {f_down/1e3:.1f} kHz")
print(f"  average = {fb_avg/1e3:.1f} kHz -> R = {r_corrected:.3f} m; "
      f"half-diff = {fd_est/1e3:.1f} kHz -> |v| = {v_est:.1f} m/s")
print()
print("Part C — Pulsed blanking (T_p = 2 us = 600 m in space, TX + 1 us recovery)")
print("-" * 74)
print(f"  earliest fully observable leading edge = c*3 us/2 = {min_full_range:.0f} m")
print(f"{'Range (m)':>10} | {'round-trip tau (us)':>19} | {'pulse observable':>16}")
print("-" * 74)
for r, frac in zip(ranges_pulsed, obs):
    print(f"{r:10.0f} | {2*r/c*1e6:19.2f} | {frac:16.1%}")
print()

assert np.isclose(tau_true, 100e-9) and np.isclose(fb_calc, 200e3)
assert np.isclose(r_stationary, 15.0)
print("TEST A PASS: stationary 15 m -> tau 100 ns -> beat 200 kHz -> 15.000 m.")

assert np.isclose(bias_manual, 0.15)
assert np.isclose(fd_cart, 133.3333, atol=0.01)
assert np.isclose(bias_cart_fast, 0.01) and np.isclose(bias_cart_slow, 0.10)
print("TEST B PASS: 2 kHz Doppler -> 0.15 m bias; cart -> 0.01 m / 0.10 m by slope.")

assert np.isclose(fb_avg, 200e3) and np.isclose(r_corrected, 15.0)
assert np.isclose(fd_est, 2e3) and np.isclose(v_est, 30.0)
print("TEST C PASS: up/down chirp average removes Doppler bias and recovers both range and speed.")

assert np.isclose(min_full_range, 450.0)
assert np.all(obs[:2] == 0.0)
assert np.allclose(obs[2:5], [0.25, 0.50, 0.75])
assert np.allclose(obs[5:], 1.0)
print("TEST D PASS: <=150 m lost; 225/300/375 m = 25/50/75% observable; >=450 m full.")

# Compact combined guard.
assert np.isclose(r_stationary, 15.0) and np.isclose(bias_manual, 0.15) and obs[0] == 0.0
print("COMBINED GUARD PASS: single beat mixes motion; single long pulse hides near range.")

print()
print("MEASUREMENT WARNING: use consecutive/up-down sweeps for motion, and choose")
print("pulse width + blanking so your required minimum range is actually observable.")

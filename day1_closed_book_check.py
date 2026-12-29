"""
Day 1 Block 8 — Closed-book calculation rework and amplitude-vs-range demo

What this script demonstrates
-----------------------------
Answers MOCK.md questions 1-4 with DIFFERENT numbers from the originals, then
demonstrates the 2-minute explanation: "Why can the range peak be correct
while the amplitude is wrong?" Both a reversible constant complex gain error
and hard clipping leave the matched-filter peak at lag 10 = 100 ns = 15 m,
while the recovered peak amplitude changes (160.0 with gain, 118.35 with
clipping, instead of the clean 200.0).

Given / assumed
---------------
    Part A (Q1): free-space monostatic power ~ 1/R^4; rework 15 -> 30 m and
                 10 -> 25 m (original MOCK Q1 says "6 dB when distance doubles")
    Part B (Q2): B = 200 MHz -> delta_R = c/(2B); lambda = 5 mm, T = 25/50 ms
                 -> delta_v = lambda/(2T); zero-padding only interpolates
    Part C (Q3): injected sinusoid sweep with g = 2.0, clip +/-1, inverse gain
                 1/g; constant gain g = 0.8 preserves slope (-1.94 dB offset)
    Part D (Q4 / 2-min answer): lab05.py LFM (c = 3e8 m/s, fs = 100 MHz,
                 N = 200, S = 10e12 Hz/s, 10-sample delay, R = 15 m),
                 gain 0.8∠+20 deg and hard clip +/-0.5 applied to the echo
                 before matched filtering

Expected lesson
---------------
Double range -> -12.04 dB power (not -6 dB); 2.5x -> -15.92 dB.
B = 200 MHz -> 0.7495 m; T = 25 -> 50 ms halves dv from 0.10 to 0.05 m/s.
Level sweep slope: constant gain stays linear, clipping flattens at peak 0.500
with H3 -23.75 dBc at A = 0.6. Range peak stays lag 10 (15 m) in all cases,
while amplitude moves 200.0 -> 160.0 -> 118.35: timing and amplitude calibration
are separate questions.
"""

import numpy as np

C = 299_792_458.0

# --- Part A: Q1 reworked with different ranges ---
db_twofold = -40 * np.log10(30.0 / 15.0)       # power ~ 1/R^4 -> 10log10((R1/R2)^4)
db_25x = -40 * np.log10(25.0 / 10.0)

# --- Part B: Q2 reworked with different B and T_coh ---
delta_r_200 = C / (2 * 200e6)
dv_25ms = 0.005 / (2 * 0.025)
dv_50ms = 0.005 / (2 * 0.050)

# --- Part C: Q3 reworked level sweep ---
THETA = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
G_TONE = 2.0


def level_sweep_entry(a):
    """Return (recovered peak, clipped fraction, H3 dBc) after inverse gain 1/G."""
    x = a * np.sin(THETA)
    driven = G_TONE * x
    clipped = np.clip(driven, -1.0, 1.0) / G_TONE
    spectrum = np.abs(np.fft.rfft(clipped))
    h3_dbc = 20 * np.log10(max(spectrum[3] / spectrum[1], 1e-15))
    return float(np.max(np.abs(clipped))), float(np.mean(np.abs(driven) > 1.0)), h3_dbc


levels = [0.2, 0.4, 0.5, 0.6, 0.8]
sweep = {a: level_sweep_entry(a) for a in levels}
constant_gain_offset_db = 20 * np.log10(0.8)

# --- Part D: Q4 / range peak correct while amplitude wrong ---
fs, N, S_pulse = 100e6, 200, 10e12
t = np.arange(N) / fs
tx = np.exp(1j * np.pi * S_pulse * t**2)
h = tx[::-1].conj()
rx = np.pad(tx, (10, 25))
gain = 0.8 * np.exp(1j * np.deg2rad(20.0))


def matched_filter_report(signal):
    y = np.convolve(signal, h)
    i = np.abs(y).argmax()
    lag = i - N + 1
    return lag, lag / fs * 3e8 / 2, float(np.abs(y[i])), float(np.rad2deg(np.angle(y[i])))


clean = matched_filter_report(rx)
gained = matched_filter_report(rx * gain)
driven_echo = rx * gain
clipped_echo = np.clip(driven_echo, -0.5, 0.5)
clipped_report = matched_filter_report(clipped_echo)
# np.clip on complex arrays clips real and imaginary parts independently.
clipped_fraction = float(np.mean((np.abs(driven_echo.real) > 0.5) |
                                 (np.abs(driven_echo.imag) > 0.5)))

print("Day 1 closed-book rework: MOCK Q1-4 with different numbers")
print("=" * 78)
print("Part A — Q1: received power scaling (free-space monostatic, ~1/R^4)")
print("-" * 78)
print(f"  15 -> 30 m (2x):    {db_twofold:.2f} dB  (NOT -6 dB; two-way spreading)")
print(f"  10 -> 25 m (2.5x):  {db_25x:.2f} dB")
print("  Check first: power vs voltage, AGC/gain setting, actual range, aspect,")
print("  multipath and noise subtraction before blaming the propagation model.")
print()
print("Part B — Q2: range / velocity resolution and zero padding")
print("-" * 78)
print(f"  B = 200 MHz -> delta_R = c/(2B) = {delta_r_200:.4f} m")
print(f"  lambda = 5 mm, T_coh = 25 ms -> delta_v = {dv_25ms:.3f} m/s; "
      f"50 ms -> {dv_50ms:.3f} m/s")
print("  Zero padding interpolates the spectrum (lab04a: 7.4 cycles 7.0 -> 7.375)")
print("  without extending T; test with two close returns, not a fine-grid peak.")
print()
print("Part C — Q3: constant gain vs clipping (g = 2.0, clip +/-1)")
print("-" * 78)
print(f"{'A':>5} | {'recovered peak':>14} | {'clipped':>9} | {'H3 (dBc)':>10}")
print("-" * 78)
for a in levels:
    pk, frac, h3 = sweep[a]
    print(f"{a:5.1f} | {pk:14.4f} | {frac:9.1%} | {h3:10.2f}")
print(f"  Constant gain g = 0.8 gives a flat {constant_gain_offset_db:+.2f} dB offset "
      f"in the level sweep; clipping flattens the slope and creates H3.")
print()
print("Part D — Q4 / 2-minute answer: range peak correct, amplitude wrong")
print("-" * 78)
print(f"  {'Echo case':<24} | {'lag':>4} | {'range (m)':>9} | {'peak':>8} | {'phase (deg)':>11}")
print("-" * 78)
for label, r in [("clean", clean), ("gain 0.8∠+20 deg", gained), ("gain + clip ±0.5", clipped_report)]:
    print(f"  {label:<24} | {r[0]:4d} | {r[1]:9.3f} | {r[2]:8.2f} | {r[3]:11.2f}")
print(f"  clipped I/Q components in echo = {clipped_fraction:.1%}; amplitude is NOT a range check.")
print()

assert np.isclose(db_twofold, -12.0412, atol=1e-3)
assert np.isclose(db_25x, -15.9176, atol=1e-3)
print("TEST A PASS: 2x range -> -12.04 dB; 2.5x range -> -15.92 dB.")

assert np.isclose(delta_r_200, 0.7494811, atol=1e-5)
assert np.isclose(dv_25ms, 0.10) and np.isclose(dv_50ms, 0.05)
print("TEST B PASS: B = 200 MHz -> 0.7495 m; doubling T_coh halves delta_v to 0.05 m/s.")

assert np.allclose([sweep[0.2][0], sweep[0.4][0], sweep[0.5][0]], [0.2, 0.4, 0.5])
assert np.isclose(sweep[0.6][0], 0.5) and np.isclose(sweep[0.8][0], 0.5)
assert np.isclose(sweep[0.6][2], -23.75, atol=0.02)
assert np.isclose(constant_gain_offset_db, -1.9382, atol=1e-3)
print("TEST C PASS: constant gain preserves slope; clipping pins peak 0.500 with H3 -23.75 dBc.")

assert clean[0] == gained[0] == clipped_report[0] == 10
assert np.isclose(clean[1], 15.0) and np.isclose(gained[1], 15.0) and np.isclose(clipped_report[1], 15.0)
assert np.isclose(clean[2], 200.0) and np.isclose(gained[2], 160.0)
assert np.isclose(gained[3], 20.0) and clipped_report[2] < gained[2]
print("TEST D PASS: lag/range stay 10 / 15 m while peak moves 200 -> 160 -> "
      f"{clipped_report[2]:.2f}; separate timing and amplitude calibration.")

# Compact combined guard.
assert db_twofold < -12.0 and np.isclose(dv_50ms, 0.05) and clipped_report[0] == 10
print("COMBINED GUARD PASS: reworked Q1-4 numbers and the range-vs-amplitude lesson hold.")

print()
print("INTERVIEW RULE: start with the direct answer, give the physical law, then")
print("name one discriminating measurement; never claim a number you did not check.")

"""
Lab 03b — Constant phase offset vs frequency-dependent delay

What this lab demonstrates
--------------------------
A single tone cannot distinguish a fixed phase rotation from a true time delay.
Phase lag from a delay tau is 360 * f * tau degrees, wrapping modulo 360 deg.
So a correction measured at one frequency is WRONG at another frequency,
whereas a delay estimated from phase slope across frequencies works at all
frequencies.

Given (topic 24):
    f1 = 100 MHz (period 10 ns), f2 = 200 MHz (period 5 ns)
    true instrument delay tau = 12 ns
    convention: h(f) = exp(-j*2*pi*f*tau), so lag magnitude = (360*f*tau) % 360

Cases:
    Part A: 100 MHz, tau = 12 ns  -> 432 deg lag -> observed 72 deg (topic 24)
    Part B: calibrate at 100 MHz, apply that constant correction at 200 MHz
            (true lag there is 144 deg) -> residual 72 deg error
    Part C: unwrap phase across 100/200 MHz -> slope -4.32 deg/MHz -> tau = 12 ns
            (wideband delay correction works at BOTH frequencies)
    Part D: tau = 2 ns at 100 MHz also gives 72 deg -> single-tone ambiguity

Expected lesson
---------------
lab03.py's complex gain correction is valid at the calibration frequency only.
For wideband signals you must calibrate delay (phase slope vs frequency), not
just one phase number, and resolve whole-cycle ambiguity.
"""

import numpy as np

F1_HZ = 100e6
F2_HZ = 200e6
TAU_S = 12e-9
TEST_SIGNAL = 0.5 * np.exp(1j * np.deg2rad(40.0))


def phase_lag_deg(f_hz, tau_s):
    """Observed phase lag in [0, 360) deg for a delay tau at frequency f."""
    return (360.0 * f_hz * tau_s) % 360.0


def channel_response(f_hz, tau_s):
    """Complex response exp(-j*2*pi*f*tau) for pure delay tau."""
    return np.exp(-1j * 2 * np.pi * f_hz * tau_s)


def print_report(label, lines):
    """Print a human-readable report for one case."""
    print(label)
    print("-" * len(label))
    for line in lines:
        print(f"  {line}")
    print()


lag_100 = phase_lag_deg(F1_HZ, TAU_S)
lag_200 = phase_lag_deg(F2_HZ, TAU_S)
corr_at_100 = 1.0 / channel_response(F1_HZ, TAU_S)  # constant correction from 100 MHz

out_100 = TEST_SIGNAL * channel_response(F1_HZ, TAU_S) * corr_at_100
out_200_wrong = TEST_SIGNAL * channel_response(F2_HZ, TAU_S) * corr_at_100
corr_delay_200 = 1.0 / channel_response(F2_HZ, TAU_S)
out_200_right = TEST_SIGNAL * channel_response(F2_HZ, TAU_S) * corr_delay_200

# Unwrap: signed phase = -360*f*tau (no modulo) for h(f) = exp(-j*2*pi*f*tau).
unwrapped_phase_100 = -360.0 * F1_HZ * TAU_S
unwrapped_phase_200 = -360.0 * F2_HZ * TAU_S
slope_deg_per_hz = (unwrapped_phase_200 - unwrapped_phase_100) / (F2_HZ - F1_HZ)
tau_estimated = -slope_deg_per_hz / 360.0

lag_ambig = phase_lag_deg(F1_HZ, 2e-9)
resid_wrong_deg = np.angle(out_200_wrong / TEST_SIGNAL, deg=True)

print("Lab 03b: constant phase correction vs true delay")
print("=" * 70)
print()
print_report("Part A — ONE TONE at 100 MHz (tau = 12 ns)", [
    f"period = {1e9/F1_HZ:.0f} ns, 1 ns lag = {360*F1_HZ*1e-9:.0f} deg",
    f"true lag = 360*f*tau = {360.0*F1_HZ*TAU_S:.0f} deg -> observed modulo 360 = {lag_100:.0f} deg",
    f"after 100 MHz calibration: phase = {np.angle(out_100/TEST_SIGNAL, deg=True):+.2f} deg (recovered)",
])
print_report("Part B — SAME CORRECTION applied at 200 MHz (WRONG)", [
    f"true lag at 200 MHz = {360.0*F2_HZ*TAU_S:.0f} deg -> observed = {lag_200:.0f} deg",
    f"constant correction removes only {lag_100:.0f} deg",
    f"residual phase error = {resid_wrong_deg:+.2f} deg ({lag_200 - lag_100:.0f} deg lag left)",
])
print_report("Part C — PHASE SLOPE across 100 and 200 MHz (RIGHT)", [
    f"unwrapped phase: {unwrapped_phase_100:.0f} deg at 100 MHz, {unwrapped_phase_200:.0f} deg at 200 MHz",
    f"slope = {slope_deg_per_hz*1e6:+.2f} deg/MHz = -2*pi*tau",
    f"recovered tau = -slope/360 = {tau_estimated*1e9:.2f} ns",
    f"after delay correction at 200 MHz: phase = {np.angle(out_200_right/TEST_SIGNAL, deg=True):+.2f} deg",
])
print_report("Part D — SINGLE-TONE AMBIGUITY at 100 MHz", [
    f"tau = 12 ns -> observed lag {lag_100:.0f} deg",
    f"tau =  2 ns -> observed lag {lag_ambig:.0f} deg",
    "Both give the SAME single-tone observation (differ by one 10 ns period).",
])

assert np.isclose(lag_100, 72.0)
assert np.allclose(out_100, TEST_SIGNAL)
print("TEST A PASS: 12 ns at 100 MHz = 432 deg -> observed 72 deg; calibration recovers test.")

assert np.isclose(lag_200, 144.0) and np.isclose(resid_wrong_deg, -72.0, atol=1e-6)
print("TEST B PASS: applying the 100 MHz phase correction at 200 MHz leaves -72 deg error.")

assert np.isclose(tau_estimated, TAU_S) and np.allclose(out_200_right, TEST_SIGNAL)
print("TEST C PASS: phase slope -4.32 deg/MHz recovers tau = 12 ns and fixes both frequencies.")

assert np.isclose(lag_ambig, lag_100)
print("TEST D PASS: 2 ns and 12 ns are indistinguishable from one 100 MHz tone.")

# Compact combined guard.
assert np.allclose(out_100, TEST_SIGNAL) and np.isclose(resid_wrong_deg, -72.0) and np.allclose(
    out_200_right, TEST_SIGNAL
)
print("COMBINED GUARD PASS: constant phase is frequency-local; delay is wideband.")

print()
print("WIDEBAND WARNING: calibrate delay (unwrap phase vs frequency) and resolve")
print("whole-cycle ambiguity; never apply a one-tone phase correction over a wide band.")

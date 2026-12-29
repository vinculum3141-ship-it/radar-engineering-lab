"""
Lab 02b — Wavelength / frequency sensitivity with other terms held fixed

What this lab demonstrates
--------------------------
In Pr = Pt*Gt*Gr*lambda^2*sigma / ((4*pi)^3 * R^4 * L), received power scales
as lambda^2 (equivalently 1/f^2) IF all other terms are held fixed.
    halve lambda (10 GHz -> 20 GHz): 20*log10(0.5) = -6.02 dB
    double lambda (10 GHz -> 5 GHz):  20*log10(2)   = +6.02 dB
The step per range doubling (-12.04 dB) does not change.

Companion to Lab 02 (same scenario, same reference plane: RX input before LNA)
-----------------------------------------------------------------------------
Given: Pt = 1 W, Gt = Gr = 10 linear, sigma = 1 m^2, L = 2,
ranges = 10, 20, 40, 80 m. Only lambda varies:

    Part A (baseline): lambda = 0.03 m  -> f = 10 GHz
    Part B (shorter):  lambda = 0.015 m -> f = 20 GHz
    Part C (longer):   lambda = 0.06 m  -> f = 5 GHz

Important physical caveat
-------------------------
This is a sensitivity study that intentionally isolates the lambda^2 factor.
In real hardware, antenna gains, aperture and RCS usually change with frequency
too. Aperture is Ae = Gr*lambda^2/(4*pi): if you held physical aperture FIXED
instead of holding Gr fixed, Gr would scale as 1/lambda^2 and the two lambda^2
factors would cancel. Never quote "higher frequency loses 6 dB" without saying
which quantities you held constant.
"""

import numpy as np

C_M_S = 3e8
PT_W = 1.0
GT = GR = 10.0
SIGMA_M2 = 1.0
LOSS = 2.0
RANGES_M = np.array([10.0, 20.0, 40.0, 80.0])


def predict_dbm(lambda_m, ranges_m):
    """Predict received power in dBm for one wavelength, all else fixed."""
    numerator = PT_W * GT * GR * lambda_m**2 * SIGMA_M2
    power_w = numerator / ((4 * np.pi) ** 3 * np.asarray(ranges_m, dtype=float) ** 4 * LOSS)
    return 10 * np.log10(power_w / 1e-3)


def print_report(label, lambda_m, dbm):
    """Print a human-readable report for one wavelength case."""
    print(label)
    print("-" * len(label))
    print(f"  lambda = {lambda_m:.3f} m, f = c/lambda = {C_M_S/lambda_m/1e9:.0f} GHz")
    print(f"  RX aperture Gr*lambda^2/(4*pi) = {GR*lambda_m**2/(4*np.pi):.3e} m^2")
    print(f"  Power at 10 m: {dbm[0]:.2f} dBm;  at 80 m: {dbm[-1]:.2f} dBm")
    print(f"  Step per doubling (dB): {np.round(np.diff(dbm), 2)}")
    print()


dbm_10ghz = predict_dbm(0.03, RANGES_M)
dbm_20ghz = predict_dbm(0.015, RANGES_M)
dbm_5ghz = predict_dbm(0.06, RANGES_M)

print("Lab 02b: wavelength sensitivity (lambda^2 with other terms fixed)")
print("=" * 68)
print()
print_report("Part A — BASELINE (lambda = 0.03 m, 10 GHz)", 0.03, dbm_10ghz)
print_report("Part B — HALVED lambda (0.015 m, 20 GHz)", 0.015, dbm_20ghz)
print_report("Part C — DOUBLED lambda (0.06 m, 5 GHz)", 0.06, dbm_5ghz)

shift_db = 20 * np.log10(0.5)
assert np.isclose(dbm_10ghz[0], -56.44, atol=0.01)
assert np.allclose(np.diff(dbm_10ghz), -40 * np.log10(2))
print("TEST A PASS: 10 GHz baseline = -56.44 dBm at 10 m, -12.04 dB per doubling.")

assert np.allclose(dbm_20ghz - dbm_10ghz, shift_db)
assert np.isclose(dbm_20ghz[0], -62.46, atol=0.01)
print(f"TEST B PASS: halving lambda -> {shift_db:.2f} dB at every range (-56.44 -> -62.46 dBm).")

assert np.allclose(dbm_5ghz - dbm_10ghz, -shift_db)
assert np.isclose(dbm_5ghz[0], -50.42, atol=0.01)
print(f"TEST C PASS: doubling lambda -> +{abs(shift_db):.2f} dB at every range (-56.44 -> -50.42 dBm).")

assert np.allclose(np.diff(dbm_20ghz), np.diff(dbm_10ghz))
assert np.allclose(np.diff(dbm_5ghz), np.diff(dbm_10ghz))
print("TEST D PASS: range slope stays -12.04 dB per doubling for all wavelengths.")

# Compact combined guard.
assert np.allclose(dbm_20ghz - dbm_10ghz, 20 * np.log10(0.5)) and np.allclose(
    dbm_5ghz - dbm_10ghz, -20 * np.log10(0.5)
)
print("COMBINED GUARD PASS: Pr ~ lambda^2 (all else fixed); range exponent unchanged.")

print()
print("SENSITIVITY WARNING: state which terms you hold constant. Holding Gr fixed")
print("means aperture shrinks as lambda^2; holding aperture fixed cancels lambda^2.")

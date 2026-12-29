"""
Lab 02a — Changing Pt or system loss: a parallel dB shift, not a slope change

What this lab demonstrates
--------------------------
Doubling transmit power Pt (+3.01 dB) and halving the additional loss L
(-3.01 dB of loss) produce the SAME constant shift of the received-power curve
at every range. The -12.04 dB per range-doubling slope (the R^4 term) is
unchanged, because Pt and L do not depend on range.

Companion to Lab 02 (same scenario, same reference plane: RX input before LNA)
-----------------------------------------------------------------------------
Given: Gt = Gr = 10 (10 dBi), lambda = 0.03 m (10 GHz), sigma = 1 m^2,
ranges = 10, 20, 40, 80 m.

Cases:
    Part A (baseline): Pt = 1 W, L = 2 (3.01 dB loss)
    Part B (double Pt): Pt = 2 W, L = 2
    Part C (no extra loss): Pt = 1 W, L = 1

Expected lesson
---------------
10*log10(2) = 3.01 dB, so Part B and Part C both shift every prediction by
+3.01 dB: -56.44 -> -53.43 dBm at 10 m, -92.57 -> -89.56 dBm at 80 m.
The step per doubling stays -12.04 dB in all three cases.
"""

import numpy as np

PT_W = 1.0
GT = GR = 10.0
LAMBDA_M = 0.03
SIGMA_M2 = 1.0
RANGES_M = np.array([10.0, 20.0, 40.0, 80.0])


def predict_dbm(pt_w, loss, ranges_m):
    """Predict received power in dBm using the monostatic radar equation."""
    numerator = pt_w * GT * GR * LAMBDA_M**2 * SIGMA_M2
    power_w = numerator / ((4 * np.pi) ** 3 * np.asarray(ranges_m, dtype=float) ** 4 * loss)
    return 10 * np.log10(power_w / 1e-3)


def print_report(label, dbm):
    """Print a human-readable report for one (Pt, L) case."""
    print(label)
    print("-" * len(label))
    for r, level in zip(RANGES_M, dbm):
        print(f"  R = {r:3.0f} m -> {level:8.2f} dBm")
    print(f"  Step per doubling (dB): {np.round(np.diff(dbm), 2)}")
    print()


dbm_a = predict_dbm(PT_W, 2.0, RANGES_M)
dbm_b = predict_dbm(2 * PT_W, 2.0, RANGES_M)
dbm_c = predict_dbm(PT_W, 1.0, RANGES_M)

print("Lab 02a: doubling Pt vs removing loss (parallel dB shift)")
print("=" * 64)
print()
print_report("Part A — BASELINE (Pt = 1 W, L = 2)", dbm_a)
print_report("Part B — DOUBLE Pt (Pt = 2 W, L = 2)", dbm_b)
print_report("Part C — NO EXTRA LOSS (Pt = 1 W, L = 1)", dbm_c)

shift_db = 10 * np.log10(2)
assert np.isclose(dbm_a[0], -56.44, atol=0.01)
assert np.allclose(np.diff(dbm_a), -40 * np.log10(2))
print("TEST A PASS: baseline = -56.44 dBm at 10 m, -12.04 dB per doubling.")

assert np.allclose(dbm_b - dbm_a, shift_db)
assert np.allclose(dbm_c - dbm_a, shift_db)
assert np.allclose(dbm_b, dbm_c)
print(
    f"TEST B PASS: double Pt and remove L both give a constant +{shift_db:.2f} dB "
    "shift at every range (identical curves)."
)

assert np.allclose(np.diff(dbm_b), np.diff(dbm_a))
assert np.allclose(np.diff(dbm_c), np.diff(dbm_a))
print("TEST C PASS: the -12.04 dB per doubling slope is unchanged in all cases.")

# Compact combined guard.
assert np.allclose(dbm_b - dbm_a, 10 * np.log10(2)) and np.allclose(dbm_c, dbm_b)
assert np.allclose(np.diff(dbm_a), np.diff(dbm_b))
print("COMBINED GUARD PASS: Pt and L shift level only; range exponent sets the slope.")

print()
print("LINK-BUDGET NOTE: +3 dB TX power and -3 dB cable loss buy the same margin,")
print("which is why loss near the antenna and PA power are interchangeable in dB.")

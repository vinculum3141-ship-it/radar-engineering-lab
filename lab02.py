"""
Lab 02 — Radar equation and link budget: why received power falls as 1/R^4

What this lab demonstrates
--------------------------
For a monostatic free-space point target, received echo power falls with the
FOURTH power of range: two spreading losses (outward + return) of 1/R^2 each.
Doubling range divides power by 16 -> -12.04 dB, not -6.02 dB.

Scenario (Block 2 / topics 16-18; continues Block 1's cart-in-aisle scenario)
---------------------------------------------------------------------------
The same cart is measured at several ranges. Before trusting any range result,
we ask: how much echo power reaches the receiver input at each range, and does
it still stand above the receiver noise floor?

Given / assumed parameters (free-space monostatic point target):
    Peak TX power Pt      = 1 W       (30 dBm)
    Antenna gains Gt = Gr = 10 linear (10 dBi each)
    Wavelength lambda     = 0.03 m    (f = c/lambda = 10 GHz)
    Target RCS sigma      = 1 m^2     (assumed constant at all aspects/ranges)
    Additional loss L     = 2 linear  (3.01 dB: cables, connectors, etc.)
    Ranges R              = 10, 20, 40, 80 m
    Power reference plane = RX antenna port / receiver input, before the LNA

What this script computes
-------------------------
1. Predicted received power P_r in watts and dBm at each range.
2. Step in dB for each doubling of range.
3. Residual = measured dBm - predicted dBm for a small example measurement set.

Expected lesson
---------------
    10 m  -> -56.44 dBm (2.27 nW)
    20 m  -> -68.49 dBm   (-12.04 dB step)
    40 m  -> -80.53 dBm   (-12.04 dB step)
    80 m  -> -92.57 dBm   (-12.04 dB step)
    Residuals (dB): [-0.06, -0.01, -0.07, -3.43]

The first three measurements track the R^4 model within 0.1 dB. The 80 m point
is 3.43 dB low: a diagnostic clue (reference plane, noise floor, RCS aspect,
clutter/multipath, gain settings), NOT a reason to rewrite the propagation model.
"""

import numpy as np

# --- Given / assumed scenario parameters ---
PT_W = 1.0        # peak transmit power, W
GT = 10.0         # TX antenna gain, linear (10 dBi)
GR = 10.0         # RX antenna gain, linear (10 dBi)
LAMBDA_M = 0.03   # wavelength, m (f = c/lambda = 3e8/0.03 = 10 GHz)
SIGMA_M2 = 1.0    # radar cross-section, m^2 (assumed constant)
LOSS = 2.0        # additional one-way/system loss factor, linear (3.01 dB)

RANGES_M = np.array([10.0, 20.0, 40.0, 80.0])
MEASURED_DBM = np.array([-56.5, -68.5, -80.6, -96.0])


def predict_received_power(pt_w, gt, gr, lambda_m, sigma_m2, loss, ranges_m):
    """Monostatic free-space point-target radar equation (linear units).

    Pr = Pt*Gt*Gr*lambda^2*sigma / ((4*pi)^3 * R^4 * L)

    Where the factors come from physically:
        outward flux at target   = Pt*Gt / (4*pi*R^2)       [W/m^2]
        intercepted power        = outward flux * sigma     [W]
        return flux at RX        = intercepted / (4*pi*R^2) [W/m^2]
        RX antenna aperture      = Gr*lambda^2 / (4*pi)     [m^2]
        received power before L  = return flux * aperture   [W]

    Multiplying gives (Pt*Gt)/(4*pi*R^2) * sigma * 1/(4*pi*R^2) *
    Gr*lambda^2/(4*pi) / L = the equation above.
    """
    numerator = pt_w * gt * gr * lambda_m**2 * sigma_m2
    denominator = (4 * np.pi) ** 3 * np.asarray(ranges_m, dtype=float) ** 4 * loss
    power_w = numerator / denominator
    # dBm = 10*log10(power in mW) = 10*log10(power in W / 1e-3)
    dbm = 10 * np.log10(power_w / 1e-3)
    return power_w, dbm


power_w, dbm = predict_received_power(
    PT_W, GT, GR, LAMBDA_M, SIGMA_M2, LOSS, RANGES_M
)
residuals_db = MEASURED_DBM - dbm
steps_db = np.diff(dbm)
expected_step_db = -40 * np.log10(2)  # R^4 -> -40*log10(2) dB per range doubling

# --- Report (human-readable) ---
print("Lab 02: radar equation / link-budget prediction")
print("=" * 68)
print("Given parameters (free-space, monostatic, point target):")
print(f"  Pt = {PT_W:.1f} W ({10*np.log10(PT_W/1e-3):.1f} dBm),  "
      f"Gt = Gr = {GT:.0f} linear ({10*np.log10(GT):.0f} dBi)")
print(f"  lambda = {LAMBDA_M:.2f} m (f = {3e8/LAMBDA_M/1e9:.0f} GHz),  "
      f"sigma = {SIGMA_M2:.1f} m^2,  L = {LOSS:.0f} ({10*np.log10(LOSS):.2f} dB)")
print("  Reference plane: RX antenna port / receiver input (before LNA)")
print()
print(f"{'Range (m)':>9} | {'Predicted (W)':>14} | {'Pred (dBm)':>11} | "
      f"{'Meas (dBm)':>11} | {'Residual (dB)':>13}")
print("-" * 68)
for r, p, pred, meas, res in zip(RANGES_M, power_w, dbm, MEASURED_DBM, residuals_db):
    print(f"{r:9.0f} | {p:14.3e} | {pred:11.2f} | {meas:11.2f} | {res:13.2f}")
print()
print(f"Step per range doubling: expected -40*log10(2) = {expected_step_db:.2f} dB")
print(f"Observed steps (dB): {np.round(steps_db, 2)}")

# --- Checks (explicit tests; asserts are silent on success, so we also print PASS) ---
# Test 1: absolute prediction at 10 m (2.27 nW = -56.44 dBm).
assert np.isclose(power_w[0], 2.27e-9, atol=0.01e-9)
assert np.isclose(dbm[0], -56.44, atol=0.01)
print(
    f"TEST 1 PASS: 10 m prediction = {power_w[0]*1e9:.2f} nW = {dbm[0]:.2f} dBm "
    "(matches topic 17 worked example)."
)

# Test 2: every doubling of range drops power by 12.04 dB (R^4, not R^2).
assert np.allclose(steps_db, expected_step_db)
print(
    f"TEST 2 PASS: all doubling steps = {expected_step_db:.2f} dB "
    "(1/R^4; 1/R^2 would give -6.02 dB)."
)

# Test 3: first three residuals are small; the 80 m point is an outlier.
assert np.allclose(residuals_db[:3], 0.0, atol=0.10)
assert np.isclose(residuals_db[-1], -3.43, atol=0.01)
print(
    f"TEST 3 PASS: first 3 residuals within +/-0.10 dB; "
    f"80 m residual = {residuals_db[-1]:.2f} dB (outlier to investigate)."
)

# Compact combined assert guard: useful if the model is refactored into a function later.
assert np.isclose(dbm[0], -56.44, atol=0.01) and np.allclose(steps_db, -40 * np.log10(2))
print("COMBINED TEST PASS: -56.44 dBm at 10 m and -12.04 dB per doubling.")

print()
print("Conclusion: compare predictions and measurements at the SAME reference plane.")
print("A -3.43 dB residual at 80 m is a check-list item (loss, noise, RCS, multipath),")
print("not proof that the R^4 propagation model is wrong.")

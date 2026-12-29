"""
Lab 02c — Removing the 80 m residual, and checking SNR against the noise floor

What this lab demonstrates
--------------------------
Part A/B: replacing the anomalous 80 m "measured" value with the model
prediction sets that residual to 0.00 dB — showing the -3.43 dB was a property
of the measurement, not of the R^4 model.

Part C: a link budget is only meaningful when signal is compared to noise at a
NAMED reference plane and bandwidth. At 290 K the thermal noise density is
about -174 dBm/Hz, so:
    P_noise = -174 + 10*log10(B_n_Hz) + NF_dB
For B_n = 10 MHz and NF = 5 dB: P_noise = -174 + 70 + 5 = -99 dBm.
A -89 dBm input gives SNR = 10 dB (2 dB short of a 12 dB requirement).
At 80 m, the predicted echo (-92.57 dBm) gives 6.43 dB SNR, while the
3.43 dB-low measurement (-96.00 dBm) gives only 3.00 dB SNR.

Companion to Lab 02 (same scenario, same reference plane: RX input before LNA)
-----------------------------------------------------------------------------
Given: Pt = 1 W, Gt = Gr = 10 linear, lambda = 0.03 m, sigma = 1 m^2, L = 2;
measured dBm = [-56.5, -68.5, -80.6, -96.0] at [10, 20, 40, 80] m.
"""

import numpy as np

PT_W = 1.0
GT = GR = 10.0
LAMBDA_M = 0.03
SIGMA_M2 = 1.0
LOSS = 2.0
RANGES_M = np.array([10.0, 20.0, 40.0, 80.0])
MEASURED_DBM = np.array([-56.5, -68.5, -80.6, -96.0])

NOISE_DENSITY_DBM_HZ = -174.0  # k*T at ~290 K
NF_DB = 5.0                    # receiver noise figure
REQUIRED_SNR_DB = 12.0         # example detection requirement


def predict_dbm(ranges_m):
    """Monostatic radar equation -> predicted power in dBm."""
    numerator = PT_W * GT * GR * LAMBDA_M**2 * SIGMA_M2
    power_w = numerator / ((4 * np.pi) ** 3 * np.asarray(ranges_m, dtype=float) ** 4 * LOSS)
    return 10 * np.log10(power_w / 1e-3)


def noise_floor_dbm(noise_bandwidth_hz, nf_db):
    """Input-referred thermal noise over an effective noise bandwidth."""
    return NOISE_DENSITY_DBM_HZ + 10 * np.log10(noise_bandwidth_hz) + nf_db


def print_report(label, dbm, residuals):
    """Print a human-readable residual report."""
    print(label)
    print("-" * len(label))
    for r, level, res in zip(RANGES_M, dbm, residuals):
        print(f"  R = {r:3.0f} m -> predicted {level:8.2f} dBm, "
              f"measured {level + res:8.2f} dBm, residual {res:6.2f} dB")
    print()


predicted_dbm = predict_dbm(RANGES_M)
residuals_a = MEASURED_DBM - predicted_dbm
measured_b = MEASURED_DBM.copy()
measured_b[-1] = predicted_dbm[-1]  # set 80 m measurement equal to prediction
residuals_b = measured_b - predicted_dbm

noise_10mhz = noise_floor_dbm(10e6, NF_DB)
noise_1mhz = noise_floor_dbm(1e6, NF_DB)
snr_example = -89.0 - noise_10mhz
snr_80_pred = predicted_dbm[-1] - noise_10mhz
snr_80_meas = MEASURED_DBM[-1] - noise_10mhz

print("Lab 02c: residual cleanup and noise floor / SNR")
print("=" * 68)
print()
print_report("Part A — BASELINE residuals (80 m is 3.43 dB low)", predicted_dbm, residuals_a)
print_report("Part B — 80 m measurement set equal to prediction", predicted_dbm, residuals_b)
print("Part C — Link budget at the RX input (before LNA)")
print("-" * 46)
print(f"  Noise density: {NOISE_DENSITY_DBM_HZ:.0f} dBm/Hz, NF = {NF_DB:.0f} dB")
print(f"  B_n = 10 MHz -> floor = -174 + 70 + 5 = {noise_10mhz:.0f} dBm")
print(f"  B_n =  1 MHz -> floor = -174 + 60 + 5 = {noise_1mhz:.0f} dBm")
print(f"  -89 dBm input at 10 MHz -> SNR = {snr_example:.1f} dB "
      f"(vs {REQUIRED_SNR_DB:.0f} dB required: {snr_example - REQUIRED_SNR_DB:+.1f} dB margin)")
print(f"  80 m predicted {predicted_dbm[-1]:.2f} dBm -> SNR = {snr_80_pred:.2f} dB")
print(f"  80 m measured  {MEASURED_DBM[-1]:.2f} dBm -> SNR = {snr_80_meas:.2f} dB")
print()

# --- Checks (explicit tests) ---
assert np.isclose(residuals_a[-1], -3.43, atol=0.01)
assert np.allclose(residuals_a[:3], 0.0, atol=0.10)
print("TEST A PASS: baseline residuals [-0.06, -0.01, -0.07, -3.43] dB.")

assert np.allclose(residuals_b, 0.0, atol=0.10)
assert np.isclose(residuals_b[-1], 0.0, atol=1e-9)
print("TEST B PASS: replacing 80 m value with prediction gives 0.00 dB residual there.")

assert np.isclose(noise_10mhz, -99.0)
assert np.isclose(noise_1mhz, -109.0)
assert np.isclose(snr_example, 10.0)
print("TEST C PASS: 10 MHz/NF 5 dB -> -99 dBm floor; -89 dBm input -> 10 dB SNR.")

assert np.isclose(snr_80_meas, 3.0, atol=0.01)
assert snr_80_meas < snr_80_pred < REQUIRED_SNR_DB
print("TEST D PASS: the 3.43 dB dip drops 80 m SNR to 3.00 dB (well below 12 dB).")

# Compact combined guard.
assert np.isclose(residuals_a[-1], -3.43, atol=0.01) and np.isclose(residuals_b[-1], 0.0, atol=1e-9)
assert np.isclose(noise_10mhz, -99.0) and snr_80_meas < REQUIRED_SNR_DB
print("COMBINED GUARD PASS: residual is in the measurement; noise floor sets detectability.")

print()
print("LINK-BUDGET WARNING: narrowing effective noise bandwidth lowers the floor")
print("by 10*log10(B_ratio) dB; always name the reference plane and bandwidth.")

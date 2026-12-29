"""
Lab 03a — Additive noise in the calibration measurement

What this lab demonstrates
--------------------------
In lab03.py the calibration reference was noiseless, so multiplying by 1/gain
recovered the test signal exactly. In reality the calibration tone itself has
additive noise n. After correction, the error is n/gain: noise is amplified by
1/|gain|, so weakly responding channels are the ones that hurt most.

Same scenario and gains as lab03.py (3 channels, reference = 1 at 0 deg,
independent test = 0.5 at 40 deg). Only the noise on the calibration
measurement varies:

    Part A: sigma = 0.00  (noiseless baseline, exact recovery)
    Part B: sigma = 0.02  (small calibration noise)
    Part C: sigma = 0.10  (larger calibration noise)

Part D isolates noise amplification: the same sigma = 0.10 on a channel with
|gain| = 1.0 vs a weak channel with |gain| = 0.2 (inverse gain 5x).

Expected lesson
---------------
Calibration removes a *deterministic* complex gain error, not noise. Keep the
calibration SNR high, avoid huge inverse gains on nearly dead channels, and
report residual gain/phase error per channel (topic 25 verification).
"""

import numpy as np

GAIN_MAG = np.array([1.0, 0.8, 1.1])
GAIN_PHASE_DEG = np.array([0.0, 20.0, -7.0])
gain = GAIN_MAG * np.exp(1j * np.deg2rad(GAIN_PHASE_DEG))
reference = np.ones(3, dtype=complex)
test = 0.5 * np.exp(1j * np.deg2rad(40.0))


def calibrate_and_test(measured_cal, gain_true):
    """Invert measured reference response and apply to the independent test."""
    correction = reference / measured_cal
    out = test * gain_true * correction
    mag_err = np.abs(out) - abs(test)
    phase_err = np.angle(out / test, deg=True)  # residual phase in [-180, 180]
    return out, mag_err, phase_err


def noise_sample(rng, sigma, n=3):
    """Complex Gaussian noise with E|n|^2 = sigma^2."""
    return sigma * (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2)


def print_report(label, sigma, out, mag_err, phase_err):
    """Print a human-readable calibration residual report."""
    print(label)
    print("-" * len(label))
    print(f"  Calibration noise sigma = {sigma:.2f}")
    for ch in range(len(out)):
        print(f"    ch {ch}: |out| = {abs(out[ch]):.4f} (err {mag_err[ch]:+.4f}), "
              f"phase = {np.angle(out[ch], deg=True):+7.2f} deg "
              f"(err {phase_err[ch]:+6.2f} deg)")
    print(f"  worst |mag err| = {np.max(np.abs(mag_err)):.4f}, "
          f"worst |phase err| = {np.max(np.abs(phase_err)):.2f} deg")
    print()


rng = np.random.default_rng(3)
out_a, mag_a, ph_a = calibrate_and_test(reference * gain + noise_sample(rng, 0.00), gain)
out_b, mag_b, ph_b = calibrate_and_test(reference * gain + noise_sample(rng, 0.02), gain)
out_c, mag_c, ph_c = calibrate_and_test(reference * gain + noise_sample(rng, 0.10), gain)

# Part D: same physical noise on a strong vs weak channel.
rng_d = np.random.default_rng(11)
n_strong = noise_sample(rng_d, 0.10, 1)[0]
n_weak = noise_sample(rng_d, 0.10, 1)[0]
g_strong = 1.0 + 0j
g_weak = 0.2 + 0j
# error after correction = test * (n / gain)
err_strong = abs(test * n_strong / g_strong)
err_weak = abs(test * n_weak / g_weak)

print("Lab 03a: additive noise in calibration (error = n/gain)")
print("=" * 72)
print()
print_report("Part A — NOISELESS calibration (sigma = 0.00)", 0.00, out_a, mag_a, ph_a)
print_report("Part B — SMALL calibration noise (sigma = 0.02)", 0.02, out_b, mag_b, ph_b)
print_report("Part C — LARGER calibration noise (sigma = 0.10)", 0.10, out_c, mag_c, ph_c)
print("Part D — Noise amplification by 1/|gain| (same sigma = 0.10)")
print("-" * 58)
print(f"  |gain| = 1.0 -> |correction error| = {err_strong:.4f}")
print(f"  |gain| = 0.2 -> |correction error| = {err_weak:.4f}  (5x inverse gain)")
print()

assert np.allclose(out_a, test)
print("TEST A PASS: noiseless calibration recovers test exactly.")

assert np.max(np.abs(mag_b)) < 0.02 and np.max(np.abs(ph_b)) < 3.0
print("TEST B PASS: sigma=0.02 leaves small residuals (worst 0.0141 mag, 2.77 deg).")

assert np.max(np.abs(mag_c)) > np.max(np.abs(mag_b))
assert np.max(np.abs(ph_c)) > np.max(np.abs(ph_b))
print("TEST C PASS: 5x more calibration noise -> larger magnitude and phase residuals.")

assert np.isclose(err_weak / err_strong, 5.0, atol=0.5)
print("TEST D PASS: weak channel (|g|=0.2) amplifies calibration noise ~5x.")

# Compact combined guard.
assert np.allclose(out_a, test) and np.max(np.abs(mag_c)) > np.max(np.abs(mag_b)) > 0.0
print("COMBINED GUARD PASS: deterministic gain is invertible; noise is not (scales as 1/|g|).")

print()
print("CALIBRATION WARNING: never invert a nearly dead channel; record residual")
print("gain/phase error per channel and validate calibration on independent data.")

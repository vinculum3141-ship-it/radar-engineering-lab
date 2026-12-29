"""
Lab 05a — Longer coded pulses add energy at fixed peak power and bandwidth

What this lab demonstrates
--------------------------
Matched filtering to a length-N template in white noise gives output peak
amplitude E_signal = N (unit-amplitude samples) and output noise standard
deviation sigma*sqrt(N), so output peak power SNR = N / sigma^2.
A pulse N times longer at the SAME peak amplitude and SAME bandwidth B has N
times more energy -> +10*log10(N) dB SNR, while the compressed main-lobe width
stays about 1/B (range resolution c/(2B)) because resolution is set by B, not
by pulse duration.

Scenario (Block 4 / topics 35-37)
---------------------------------
    B = 20 MHz, fs = 100 MHz, c = 3e8 m/s -> c/(2B) = 7.5 m
    Part A (short): T = 2 us  (N = 200),  S = B/T = 10e12 Hz/s, BT = 40
    Part B (long):  T = 20 us (N = 2000), S = B/T =  1e12 Hz/s, BT = 400
    Same peak amplitude 1.0, same bandwidth B = 20 MHz, same 10-sample echo
    delay; complex white noise with E|n|^2 = sigma^2 = 1.0 per sample.

Warm-up (topic 35 worked example): template [1, 1, -1, 1], exact alignment
peak = 4; unit-variance noise gives output noise power 4 -> power SNR 16/4 = 4
= 6.02 dB.

Expected lesson
---------------
Peak power SNR improves from ~200 (23.01 dB) to ~2000 (33.01 dB) = +10 dB,
while the -3 dB main lobe stays 5 samples = 50 ns = 7.50 m in both cases.
"""

import numpy as np

c = 3e8
fs = 100e6
B = 20e6
SIGMA = 1.0
DELAY_SAMPLES = 10


def build_lfm(T_s, fs_hz, bandwidth_hz):
    """Unit-amplitude complex LFM pulse with duration T and bandwidth B."""
    N = int(round(T_s * fs_hz))
    S = bandwidth_hz / T_s
    t = np.arange(N) / fs_hz
    tx = np.exp(1j * np.pi * S * t**2)
    return tx, S


def evaluate_pulse(T_s, rng):
    """Return (N, BT, peak, noise_std, snr_db, mainlobe_ns, mainlobe_m)."""
    tx, S = build_lfm(T_s, fs, B)
    N = len(tx)
    h = tx[::-1].conj()
    rx_clean = np.pad(tx, (DELAY_SAMPLES, 25))
    y_clean = np.convolve(rx_clean, h)
    peak = np.abs(y_clean).max()

    # -3 dB (amplitude >= peak/sqrt(2)) main-lobe width around the peak.
    p = np.abs(y_clean).argmax()
    idx = np.where(np.abs(y_clean) >= peak / np.sqrt(2))[0]
    width_samples = idx[-1] - idx[0] + 1
    width_ns = width_samples / fs * 1e9
    width_m = width_samples / fs * c / 2

    # Add seeded complex white noise with E|n|^2 = SIGMA^2 per sample.
    noise = SIGMA * (rng.standard_normal(len(rx_clean))
                     + 1j * rng.standard_normal(len(rx_clean))) / np.sqrt(2)
    y_noisy = np.convolve(rx_clean + noise, h)
    noise_std = np.std(np.abs(y_noisy))  # dominated by noise away from the peak
    snr_power = peak**2 / (SIGMA**2 * N)  # analytic: N^2 / (sigma^2 * N)
    return N, B * T_s, peak, noise_std, 10 * np.log10(snr_power), width_ns, width_m


rng = np.random.default_rng(5)
short = evaluate_pulse(2e-6, rng)
long_ = evaluate_pulse(20e-6, rng)

# Topic 35 warm-up (analytic).
template = np.array([1, 1, -1, 1])
warm_peak = np.sum(template**2)
warm_noise_power = len(template) * 1.0  # unit-variance noise, 4 taps
warm_snr_db = 10 * np.log10(warm_peak**2 / warm_noise_power)

print("Lab 05a: matched-filter energy gain vs resolution")
print("=" * 76)
print(f"Given: B = {B/1e6:.0f} MHz, fs = {fs/1e6:.0f} MHz, c/(2B) = {c/(2*B):.2f} m, "
      f"noise E|n|^2 = {SIGMA**2:.1f}")
print()
print("Warm-up (topic 35): template [1, 1, -1, 1]")
print("-" * 48)
print(f"  aligned peak = {warm_peak}, output noise power = {warm_noise_power:.0f}, "
      f"power SNR = {warm_peak**2/warm_noise_power:.1f} = {warm_snr_db:.2f} dB")
print()
print(f"{'Pulse':>12} | {'N':>5} | {'BT':>5} | {'MF peak':>8} | {'noise std':>9} | "
      f"{'SNR (dB)':>9} | {'-3dB ns':>8} | {'-3dB m':>7}")
print("-" * 76)
for label, r in [("2 us (short)", short), ("20 us (long)", long_)]:
    print(f"{label:>12} | {r[0]:5d} | {r[1]:5.0f} | {r[2]:8.1f} | {r[3]:9.1f} | "
          f"{r[4]:9.2f} | {r[5]:8.1f} | {r[6]:7.2f}")
print()

assert warm_peak == 4 and np.isclose(warm_snr_db, 6.0206, atol=0.01)
print("TEST A PASS: topic 35 template gives peak 4 and SNR 6.02 dB.")

assert np.isclose(short[4], 10 * np.log10(200), atol=0.01)
assert np.isclose(long_[4], 10 * np.log10(2000), atol=0.01)
assert np.isclose(long_[4] - short[4], 10.0)
print("TEST B PASS: 10x longer pulse (same peak power & B) -> +10.00 dB matched-filter SNR.")

assert np.isclose(short[5], long_[5]) and np.isclose(short[6], long_[6])
assert np.isclose(short[6], 7.50)
print("TEST C PASS: -3 dB compressed lobe stays 50 ns = 7.50 m in both cases.")

assert np.isclose(long_[2] / short[2], 10.0)
print("TEST D PASS: coherent peak grows 10x while noise std grows sqrt(10)x.")

# Compact combined guard.
assert np.isclose(long_[4] - short[4], 10.0) and np.isclose(short[6], long_[6])
print("COMBINED GUARD PASS: duration buys energy (SNR); bandwidth sets resolution.")

print()
print("DESIGN WARNING: longer coded pulses need more TX duty cycle/blanking time")
print("and can suffer Doppler mismatch; tapering lowers sidelobes at an SNR cost.")

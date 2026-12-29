"""
Lab 04a — FFT leakage, Hann windowing, and zero-padding

What this lab demonstrates
--------------------------
Change ONE thing in lab04.py: the tone completes 7.4 cycles in 64 samples
instead of exactly 7. With the same unpadded 64-point FFT, a rectangular
(implicit) window then leaks energy into neighbouring bins (-16.24 dBc) and
loses peak amplitude (0.7569 vs 1.0000, ~2.4 dB scalloping). Applying a Hann
window tapers the record edges and lowers sidelobes (-32.27 dBc) at the cost
of a broader main lobe (1 vs 2 bins here; 1.71x on the interpolated envelope)
and ~1.83 dB white-noise SNR loss.
Zero-padding the FFT (16x) interpolates the spectrum so we see the true
continuous sidelobe envelope and true peak location (7.375 bins), but does
NOT add physical resolution because the 64-sample record is unchanged.

Given / assumed (Block 6 / topics 28-29, manual Lab 4 next test)
---------------------------------------------------------------
    N = 64 samples, tone = exp(2j*pi*cycles*n/64), cycles in {7.0, 7.4}
    Rectangular window w = 1 (coherent gain N = 64)
    Hann window w = np.hanning(64), sum(w) = 31.5, SNR loss =
        10*log10(sum(w)^2 / (N*sum(w^2))) = -1.83 dB
    FFT padding factor 16 -> 1024-point FFT for envelope measurement only
    Sidelobe metric: worst bin >= 2 (64-sample) bins from the peak, dBc,
    relative to peak power; -3 dB width on amplitude >= peak/sqrt(2).

Expected lesson
---------------
Unpadded 64-point FFT (same length as lab04.py):
  7.0 cycles rect: peak bin 7, amp 1.0000, sidelobe ~-308 dBc (numeric zero)
  7.0 cycles Hann: peak bin 7, amp 1.0000, sidelobe -53.77 dBc
  7.4 cycles rect: peak bin 7, amp 0.7569, sidelobe -16.24 dBc
  7.4 cycles Hann: peak bin 7, amp 0.9039, sidelobe -32.27 dBc
16x-padded envelope for 7.4 cycles: peak at 7.375 bins; rect -17.80 dBc /
  0.875-bin width vs Hann -31.46 dBc / 1.500-bin width.
Hann cuts sidelobes ~14 dB but widens the main lobe ~1.7x and costs 1.83 dB SNR;
padding only interpolates the same 64-sample observation.
"""

import numpy as np

N = 64
PAD = 16
RECT = np.ones(N)
HANN = np.hanning(N)


def spectrum(tone, window, pad=1):
    """Window, zero-pad to N*pad, FFT and normalise by the window's coherent gain."""
    return np.abs(np.fft.fft(tone * window, N * pad)) / window.sum()


def metrics(spec, pad=1):
    """Return (peak_bin_in_64_bin_units, peak_amp, worst_sidelobe_dbc, -3dB width in bins)."""
    power = spec**2
    i = power.argmax()
    guard = 2 * pad                          # exclude +/-2 bins (64-sample units)
    mask = np.ones(len(power), dtype=bool)
    mask[max(0, i - guard):i + guard + 1] = False
    sidelobe_dbc = 10 * np.log10(power[mask].max() / power[i])
    above = np.where(spec >= spec[i] / np.sqrt(2))[0]
    groups = np.split(above, np.where(np.diff(above) > 1)[0] + 1)
    main = groups[np.argmin([abs(g[0] - i) for g in groups])]
    return i / pad, spec[i], sidelobe_dbc, len(main) / pad


n = np.arange(N)
tone_7 = np.exp(2j * np.pi * 7.0 * n / N)
tone_74 = np.exp(2j * np.pi * 7.4 * n / N)

# Unpadded (64-point) comparison — same FFT length as lab04.py.
rows = {
    "7.0 rect": metrics(spectrum(tone_7, RECT)),
    "7.0 Hann": metrics(spectrum(tone_7, HANN)),
    "7.4 rect": metrics(spectrum(tone_74, RECT)),
    "7.4 Hann": metrics(spectrum(tone_74, HANN)),
}
# Interpolated 16x-padded envelope for the off-bin tone.
pad_rows = {
    "7.4 rect (16x)": metrics(spectrum(tone_74, RECT, pad=PAD), pad=PAD),
    "7.4 Hann (16x)": metrics(spectrum(tone_74, HANN, pad=PAD), pad=PAD),
}
hann_snr_loss_db = 10 * np.log10(HANN.sum()**2 / (N * np.sum(HANN**2)))

print("Lab 04a: leakage, Hann window and zero-padding (N = 64 samples)")
print("=" * 82)
print("Sidelobe = worst power >= 2 bins from peak (dBc); width = -3 dB amplitude envelope")
print(f"Hann coherent-gain / white-noise SNR loss = {hann_snr_loss_db:.2f} dB "
      f"(sum(w) = {HANN.sum():.1f} vs rectangular {RECT.sum():.0f})")
print()
print("Unpadded 64-point FFT (same length as lab04.py):")
print(f"{'Case':>10} | {'peak bin':>9} | {'peak amp':>9} | {'sidelobe (dBc)':>15} | "
      f"{'-3 dB width (bin)':>18}")
print("-" * 82)
for label, (pk, amp, sll, width) in rows.items():
    print(f"{label:>10} | {pk:9.3f} | {amp:9.4f} | {sll:15.2f} | {width:18.3f}")
print()
print("16x-padded envelope for the off-bin 7.4-cycle tone (interpolation ONLY):")
print(f"{'Case':>16} | {'peak bin':>9} | {'peak amp':>9} | {'sidelobe (dBc)':>15} | "
      f"{'-3 dB width (bin)':>18}")
print("-" * 82)
for label, (pk, amp, sll, width) in pad_rows.items():
    print(f"{label:>16} | {pk:9.3f} | {amp:9.4f} | {sll:15.2f} | {width:18.3f}")
print()

assert np.isclose(rows["7.0 rect"][0], 7.0) and np.isclose(rows["7.0 rect"][1], 1.0)
assert rows["7.0 rect"][2] < -100.0
print("TEST A PASS: 7 integer cycles in 64 samples -> exact bin 7, amp 1.000, no leakage.")

assert np.isclose(rows["7.4 rect"][0], 7.0) and np.isclose(rows["7.4 rect"][1], 0.756875, atol=1e-5)
assert np.isclose(rows["7.4 rect"][2], -16.24, atol=0.05)
print("TEST B PASS: 7.4 cycles leaks into other bins (-16.24 dBc) and loses ~2.4 dB peak amplitude.")

assert np.isclose(rows["7.4 Hann"][1], 0.903932, atol=1e-5)
assert rows["7.4 Hann"][2] < rows["7.4 rect"][2] - 14.0
assert rows["7.4 Hann"][3] > rows["7.4 rect"][3]
assert np.isclose(pad_rows["7.4 Hann (16x)"][3] / pad_rows["7.4 rect (16x)"][3], 1.5 / 0.875, atol=0.01)
assert np.isclose(hann_snr_loss_db, -1.8293, atol=0.01)
print("TEST C PASS: Hann lowers sidelobes ~15 dB but widens main lobe ~1.71x and costs 1.83 dB SNR.")

assert np.isclose(pad_rows["7.4 rect (16x)"][0], 7.375, atol=0.01)
assert np.isclose(pad_rows["7.4 Hann (16x)"][0], 7.375, atol=0.01)
print("TEST D PASS: padding interpolates the same 64-sample record (peak 7.375), not new resolution.")

# Compact combined guard.
assert np.isclose(rows["7.0 rect"][0], 7.0) and rows["7.4 Hann"][2] < rows["7.4 rect"][2]
print("COMBINED GUARD PASS: window choice trades sidelobes vs main-lobe width; padding only interpolates.")

print()
print("PROCESSING RULE: keep raw samples; choose a window for the scene (weak")
print("neighbour -> lower sidelobes; close equal targets -> narrower main lobe).")

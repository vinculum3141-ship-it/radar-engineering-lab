"""
Lab 05b — Range resolution: bandwidth, two targets, and sampling vs resolution

What this lab demonstrates
--------------------------
For an ideal monostatic waveform of effective bandwidth B, the nominal
separability scale is delta_R = c/(2B) (criterion-dependent; topic 37).
Two equal reflectors are distinguishable only when their separation is around
or above that scale; finer sampling/interpolation refines the display grid, NOT
the physical width of the matched-filter main lobe.

Given / assumed:
    c = 299_792_458 m/s (matches practice/tasks.py), B = 150 MHz, T = 10 us
    -> delta_R = c/(2B) = 0.999308 m ~ 1.0 m, time-bandwidth product BT = 1500
    Two reflectors at R1 = 15 m and R2 = 15 + dR, fs = 600 MHz (4x B)
    Valley-depth criterion: resolved if the valley between peaks is >= 3 dB
    below the weaker of the two peaks.

Expected lesson
---------------
delta_R(150 MHz) = 0.9993 m; 0.75 m needs B = 199.86 MHz (~200 MHz).
0.50 m (0.00 dB valley) and 0.75 m (-2.15 dB) are merged under the 3 dB
criterion; 1.0 m (-69.54 dB), 1.5 m (-7.63 dB), 2.0 m (-57.49 dB) resolve.
Doubling fs from 600 to 1200 MHz halves the grid (0.25 -> 0.125 m) while the
-3 dB main lobe stays ~0.75-0.87 m (approaching 0.886/B = 0.89 m).
"""

import numpy as np

C = 299_792_458.0
B = 150e6
T = 10e-6
S = B / T
R0 = 15.0
FS_TWO = 600e6
SEPARATIONS = np.array([0.5, 0.75, 1.0, 1.5, 2.0])


def range_resolution(bandwidth_hz, c=C):
    """Ideal monostatic range resolution from effective bandwidth."""
    return c / (2 * bandwidth_hz)


def make_lfm(fs_hz):
    """Unit-amplitude LFM pulse of duration T and bandwidth B at sample rate fs."""
    N = int(round(T * fs_hz))
    t = np.arange(N) / fs_hz
    return np.exp(1j * np.pi * S * t**2)


def matched_filter_response(rx, tx):
    """Convolve with time-reversed conjugate of tx (correlation)."""
    return np.abs(np.convolve(rx, tx[::-1].conj()))


def valley_depth_db(dr_m, fs_hz):
    """Valley between two equal echoes separated by dr_m (dB vs weaker peak)."""
    tx = make_lfm(fs_hz)
    N = len(tx)
    d1 = int(round(2 * R0 / C * fs_hz))
    d2 = int(round(2 * (R0 + dr_m) / C * fs_hz))
    rx = np.zeros(d2 + N + 10, dtype=complex)
    rx[d1:d1 + N] += tx
    rx[d2:d2 + N] += tx
    y = matched_filter_response(rx, tx)
    p1, p2 = d1 + N - 1, d2 + N - 1
    valley = y[p1:p2 + 1].min()
    return 20 * np.log10(valley / min(y[p1], y[p2]))


def mainlobe_width_m(fs_hz):
    """-3 dB width of the compressed main lobe for one echo, in meters."""
    tx = make_lfm(fs_hz)
    N = len(tx)
    d = int(round(2 * R0 / C * fs_hz))
    rx = np.pad(tx, (d, 10))
    y = matched_filter_response(rx, tx)
    p = y.argmax()
    idx = np.where(y >= y[p] / np.sqrt(2))[0]
    width_samples = idx[-1] - idx[0] + 1
    return width_samples, width_samples / fs_hz * C / 2


dr_ideal = range_resolution(B)
b_for_075 = C / (2 * 0.75)
valleys = [(dr, valley_depth_db(dr, FS_TWO)) for dr in SEPARATIONS]
resolved = {dr: (v <= -3.0) for dr, v in valleys}
grid_600, lobe_600 = mainlobe_width_m(600e6)
grid_1200, lobe_1200 = mainlobe_width_m(1200e6)

print("Lab 05b: range resolution — two targets vs sampling rate")
print("=" * 76)
print(f"Given: c = {C:.0f} m/s, B = {B/1e6:.0f} MHz, T = {T*1e6:.0f} us, "
      f"BT = {B*T:.0f}, delta_R = c/(2B) = {dr_ideal:.6f} m")
print(f"       required B for 0.75 m separation = {b_for_075/1e6:.2f} MHz (~200 MHz)")
print()
print("Part A — Two equal reflectors at 15 m and 15 + dR (fs = 600 MHz)")
print("-" * 76)
print(f"{'dR (m)':>7} | {'valley vs weaker peak (dB)':>26} | {'resolved (>=3 dB dip)':>22}")
print("-" * 76)
for dr, v in valleys:
    print(f"{dr:7.2f} | {v:26.2f} | {'YES' if resolved[dr] else 'NO':>22}")
print("  (valley depth ripples with sample phase and LFM sidelobes; state the")
print("   valley-depth criterion whenever you claim two targets are separated.)")
print()
print("Part B — Finer sampling does not change physical resolution (same B = 150 MHz)")
print("-" * 76)
print(f"  fs =  600 MHz: grid = {C/(2*600e6):.3f} m, -3 dB lobe = {grid_600} samp = {lobe_600:.3f} m")
print(f"  fs = 1200 MHz: grid = {C/(2*1200e6):.3f} m, -3 dB lobe = {grid_1200} samp = {lobe_1200:.3f} m")
print(f"  theoretical -3 dB lobe ~ 0.886*c/(2B) = {0.886*dr_ideal:.3f} m in both cases")
print()

assert np.isclose(dr_ideal, 0.9993081933)
assert np.isclose(range_resolution(100e6), 1.49896229, atol=1e-6)
assert np.isclose(b_for_075 / 1e6, 199.861639, atol=1e-3)
print("TEST A PASS: c/(2B) = 0.999308 m at 150 MHz; ~200 MHz needed for 0.75 m.")

assert not resolved[0.5] and not resolved[0.75]
assert resolved[1.0] and resolved[1.5] and resolved[2.0]
print("TEST B PASS: under the 3 dB valley criterion, <~0.75 m merged, >=1.0 m resolved.")

assert np.isclose(C / (2 * 1200e6), C / (2 * 600e6) / 2)
assert 0.70 < lobe_600 < 0.95 and 0.70 < lobe_1200 < 0.95
print("TEST C PASS: doubling fs halves the sample grid but the ~0.9 m main lobe persists.")

# Compact combined guard (matches practice/tasks.py expectation).
assert np.isclose(range_resolution(150e6), 0.9993081933) and not resolved[0.5] and resolved[1.0]
print("COMBINED GUARD PASS: bandwidth sets resolution; sampling only sets the grid.")

print()
print("RESOLUTION WARNING: display precision (e.g. a 1 cm readout) is not")
print("the ability to separate two comparable targets at the same bearing.")

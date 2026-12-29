"""
Lab 03 — Receiver calibration: a constant complex gain error is reversible

What this lab demonstrates
--------------------------
Each receiver channel has a fixed complex gain (amplitude scale + phase
rotation). If you measure that gain with a known reference, you can invert it
and recover a DIFFERENT test signal exactly. This is a linear, reversible
impairment — the opposite of clipping/nonlinear distortion.

Scenario (Block 3 / topics 21-27; continues the cart radar chain)
----------------------------------------------------------------
Three receive channels are measured with an identical complex reference of
1.0 at 0 degrees. The true per-channel responses are:

    channel 0: magnitude 1.0, phase   0 deg   -> gain 1.0
    channel 1: magnitude 0.8, phase +20 deg   -> gain 0.8 * exp(+j20 deg)
    channel 2: magnitude 1.1, phase  -7 deg   -> gain 1.1 * exp(-j7 deg)

Given / assumed:
    reference = [1, 1, 1] (unit amplitude, 0 deg)
    independent test signal = 0.5 at 40 deg (different amplitude AND phase,
        so the test cannot pass by returning the reference or a constant)
    no additive noise; constant complex gain (no frequency-dependent delay)

What this script computes
-------------------------
1. measured = reference * gain              (what the receiver outputs)
2. correction = reference / measured = 1/gain (calibration coefficients)
3. out = test * gain * correction           (corrected independent test)

Expected lesson
---------------
Magnitude [0.5 0.5 0.5], Phase (deg) [40. 40. 40.] -> out == test exactly.
Caveats: this holds only for a noiseless, single-frequency, constant complex
gain. Additive noise (lab03a), delay across frequency (lab03b), and clipping
(lab03c) are NOT removed this way.
"""

import numpy as np

# --- Given per-channel complex gains (linear magnitude, degrees) ---
GAIN_MAG = np.array([1.0, 0.8, 1.1])
GAIN_PHASE_DEG = np.array([0.0, 20.0, -7.0])
# np.exp(1j*theta) = cos(theta) + j*sin(theta); np.deg2rad converts degrees to rad.
gain = GAIN_MAG * np.exp(1j * np.deg2rad(GAIN_PHASE_DEG))
reference = np.ones(3, dtype=complex)

# --- Calibration measurement and inverse correction ---
measured = reference * gain
# correction = reference / measured = 1/gain: divides out both amplitude and phase.
correction = reference / measured

# --- Independent test (different amplitude and phase from the reference) ---
test = 0.5 * np.exp(1j * np.deg2rad(40.0))
out = test * gain * correction

# --- Report (human-readable) ---
print("Lab 03: receiver calibration / complex gain inversion")
print("=" * 78)
print("Given: constant complex gain per channel; noiseless; single frequency")
print(f"Independent test signal: amplitude {abs(test):.3f}, phase {np.angle(test, deg=True):.1f} deg")
print()
print(f"{'Ch':>2} | {'|g|':>5} | {'phase g':>8} | {'|corr|':>7} | {'corr ph':>8} | "
      f"{'|out|':>6} | {'phase out':>9} | {'|err|':>7}")
print("-" * 78)
for ch, (g, c, o) in enumerate(zip(gain, correction, out)):
    print(f"{ch:2d} | {abs(g):5.3f} | {np.angle(g, deg=True):8.2f} | "
          f"{abs(c):7.3f} | {np.angle(c, deg=True):8.2f} | "
          f"{abs(o):6.3f} | {np.angle(o, deg=True):9.2f} | {abs(o - test):7.2e}")

# --- Checks (explicit tests; asserts are silent on success, so we also print PASS) ---
assert np.allclose(measured * correction, reference)
print("TEST 1 PASS: calibration correction exactly inverts the measured reference response.")

assert np.allclose(np.abs(out), 0.5)
assert np.allclose(np.angle(out, deg=True), 40.0)
print("TEST 2 PASS: all 3 channels recover test magnitude 0.500 and phase 40.00 deg.")

assert not np.allclose(out, reference) and np.isclose(np.abs(test), 0.5)
print("TEST 3 PASS: independent test is neither the reference nor a constant (real check).")

# Compact combined assert guard (kept from the original lab).
assert np.allclose(out, test)
print("COMBINED TEST PASS: out == test on every channel (constant complex gain is reversible).")

print()
print("LIMITS: additive noise is amplified by 1/|g| (lab03a); one tone cannot")
print("calibrate frequency-dependent delay (lab03b); clipping is irreversible (lab03c).")

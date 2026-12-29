"""
Lab 03d — Friis noise-figure cascade: why front-end loss hurts twice

What this lab demonstrates
--------------------------
A passive loss L at 290 K has noise factor F1 = L and available gain G1 = 1/L.
Placed BEFORE an LNA with noise factor F2, the Friis formula gives:

    F_total = F1 + (F2 - 1)/G1 = L + (F2 - 1)*L = L*F2
    => NF_total = NF_loss + NF_LNA  (for passive loss at 290 K)

So a 3.01 dB loss (linear factor 2.0) before a 2.00 dB NF LNA gives
F_total = 2 + (1.5849 - 1)/0.5 = 3.1698 -> 5.01 dB combined NF.
The loss attenuates the signal AND raises the effective noise figure by its
full loss value.

Contrast: put the SAME 3.01 dB loss AFTER a 20 dB LNA (G = 100, NF = 2 dB):
    F_total = 1.5849 + (2 - 1)/100 = 1.5949 -> 2.03 dB combined NF.

Given / assumed:
    T = 290 K -> noise density -174 dBm/Hz
    B_n = 10 MHz (same as Block 2c), L = 2.0 (3.01 dB), LNA NF = 2.00 dB,
    LNA gain = 20 dB (used only in the reversed-order comparison)

Expected lesson
---------------
Low-noise gain early sets the system noise figure; loss before that gain costs
dB-for-dB in sensitivity (-98.99 vs -101.97 dBm floor in our example).
"""

import numpy as np

T_K = 290.0
NOISE_DENSITY_DBM_HZ = -174.0
B_N_HZ = 10e6

LOSS_LINEAR = 2.0              # 3.01 dB passive loss at 290 K
LNA_NF_DB = 2.0
LNA_GAIN_DB = 20.0             # linear gain 100, for reordered comparison


def db_to_lin(db):
    return 10 ** (db / 10)


def lin_to_db(lin):
    return 10 * np.log10(lin)


def friis_two_stages(f1, g1, f2):
    """Friis cascade for two stages: F = F1 + (F2 - 1)/G1 (all linear)."""
    return f1 + (f2 - 1) / g1


def noise_floor_dbm(bw_hz, nf_db):
    return NOISE_DENSITY_DBM_HZ + 10 * np.log10(bw_hz) + nf_db


# --- Case A: passive loss BEFORE the LNA ---
f_loss = LOSS_LINEAR             # passive at 290 K: F = L
g_loss = 1.0 / LOSS_LINEAR       # passive at 290 K: G = 1/L
f_lna = db_to_lin(LNA_NF_DB)
f_case_a = friis_two_stages(f_loss, g_loss, f_lna)
nf_case_a = lin_to_db(f_case_a)
floor_a = noise_floor_dbm(B_N_HZ, nf_case_a)

# --- Case B: same loss AFTER a 20 dB LNA ---
g_lna = db_to_lin(LNA_GAIN_DB)
f_case_b = friis_two_stages(f_lna, g_lna, f_loss)
nf_case_b = lin_to_db(f_case_b)
floor_b = noise_floor_dbm(B_N_HZ, nf_case_b)

print("Lab 03d: Friis cascade — loss before vs after the LNA")
print("=" * 70)
print(f"Given: T = {T_K:.0f} K (-174 dBm/Hz), B_n = {B_N_HZ/1e6:.0f} MHz, "
      f"loss = {LOSS_LINEAR:.1f} ({lin_to_db(LOSS_LINEAR):.2f} dB), "
      f"LNA NF = {LNA_NF_DB:.2f} dB")
print()
print("Part A — 3.01 dB passive loss BEFORE 2 dB NF LNA")
print("-" * 58)
print(f"  F1 = L = {f_loss:.4f}, G1 = 1/L = {g_loss:.4f}, F2 = {f_lna:.4f}")
print(f"  F = F1 + (F2 - 1)/G1 = {f_loss:.1f} + ({f_lna:.4f} - 1)/{g_loss:.4f} = {f_case_a:.4f}")
print(f"  NF_total = {nf_case_a:.2f} dB (= NF_loss {lin_to_db(LOSS_LINEAR):.2f} + NF_LNA {LNA_NF_DB:.2f})")
print(f"  Noise floor at 10 MHz = -174 + 70 + {nf_case_a:.2f} = {floor_a:.2f} dBm")
print()
print(f"Part B — SAME loss AFTER a {LNA_GAIN_DB:.0f} dB LNA")
print("-" * 58)
print(f"  F1 = {f_lna:.4f}, G1 = {g_lna:.0f}, F2 = {f_loss:.1f}")
print(f"  F = {f_lna:.4f} + ({f_loss:.1f} - 1)/{g_lna:.0f} = {f_case_b:.4f}")
print(f"  NF_total = {nf_case_b:.2f} dB")
print(f"  Noise floor at 10 MHz = -174 + 70 + {nf_case_b:.2f} = {floor_b:.2f} dBm")
print()

assert np.isclose(lin_to_db(LOSS_LINEAR), 3.0103, atol=0.01)
assert np.isclose(f_case_a, 3.1698, atol=0.001)
assert np.isclose(nf_case_a, 5.01, atol=0.01)
print("TEST A PASS: 3.01 dB loss before 2 dB NF LNA -> F = 3.1698, NF = 5.01 dB.")

assert np.isclose(floor_a, -98.99, atol=0.01)
print("TEST B PASS: at 10 MHz the floor is -98.99 dBm (matches Block 2's ~-99 dBm).")

assert np.isclose(nf_case_b, 2.03, atol=0.01)
assert nf_case_b < nf_case_a and floor_b < floor_a
print("TEST C PASS: moving the same loss after 20 dB of LNA gain -> NF 2.03 dB, "
      f"floor improves by {floor_a - floor_b:.2f} dB.")

# Compact combined guard.
assert np.isclose(nf_case_a, lin_to_db(LOSS_LINEAR) + LNA_NF_DB) and nf_case_b < nf_case_a
print("COMBINED GUARD PASS: passive loss at 290 K adds its full dB to NF when before gain.")

print()
print("ARCHITECTURE WARNING: put low-noise gain early to set NF, but leave enough")
print("headroom (P1dB / ADC full scale) so strong nearby tones do not compress.")

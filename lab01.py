"""
Lab 01 — Measurement acceptance: why the denominator matters

What this lab demonstrates
--------------------------
The same measurement data can pass or fail depending on which observations you
count in the denominator.

Scenario (Block 1 / topics 01-03)
--------------------------------
We ran a range-measurement test with 100 scheduled observations.
The acceptance criterion was defined BEFORE looking at the results:

    PASS if >= 95% of ALL scheduled observations have |range error| <= 0.20 m.
    Missing observations count as scheduled and do NOT count as passes.

Observed range errors (meters):
    94 observations at  +0.08 m   -> within tolerance (pass)
     1 observation  at  +0.25 m   -> outside tolerance (fail)
     1 observation  at  -0.30 m   -> outside tolerance (fail)
     4 observations     missing   -> no usable report (counted as not passing)

What this script computes
-------------------------
1. Pass rate over ALL scheduled observations (includes missing as failures).
2. Pass rate over RETURNED observations only (ignores missing).

Expected lesson
---------------
The two rates are different even though the data is identical:
    all-scheduled rate = 94/100 = 0.9400  -> FAIL (below 95% limit)
    returned-only rate = 94/96  = 0.9792  -> PASS if missing data is ignored

The denominator is part of the measurement claim.
"""

import numpy as np

# --- Scenario parameters (given / defined before looking at results) ---
SCHEDULED = 100
PASS_LIMIT = 0.95      # 95% of scheduled observations must pass
TOLERANCE_M = 0.20     # acceptable absolute range error in meters

# --- Observed range errors (meters) ---
# np.full(n, value) creates an array with n repeated values.
# np.r_[...] concatenates values/arrays into one 1D NumPy array.
# np.nan means "missing / not a number" (no usable measurement).
errors_m = np.r_[
    np.full(94, 0.08),  # 94 good measurements: within +/-0.20 m
    0.25,               # 1 bad measurement: too high
    -0.30,              # 1 bad measurement: too low (sign indicates direction)
    np.full(4, np.nan), # 4 missing measurements: no usable report
]

# --- Evaluate each observation ---
# np.isfinite(x) is True for normal numbers and False for NaN/inf.
# np.abs(x) gives absolute value (distance from zero error).
# "&" combines boolean conditions element-by-element.
is_returned = np.isfinite(errors_m)
is_within_tolerance = np.abs(errors_m) <= TOLERANCE_M
is_good = is_returned & is_within_tolerance  # returned AND within tolerance

# --- Compute pass rates ---
# .mean() on a boolean array treats True=1 and False=0, so it gives the fraction.
# .sum() counts how many True values there are.
all_scheduled_rate = is_good.mean()                      # denominator = all 100
returned_only_rate = is_good.sum() / is_returned.sum()   # denominator = 96 returned

# --- Report results (human-readable) ---
print("Lab 01: acceptance criteria / denominator check")
print("=" * 52)
print(f"Scheduled observations:                         {SCHEDULED}")
print(f"Returned observations:                          {int(is_returned.sum())}")
print(f"Missing observations:                           {int((~is_returned).sum())}")
print(f"Within tolerance (|error| <= {TOLERANCE_M:.2f} m):             {int(is_good.sum())}")
print()
print(f"Pass limit (defined before results):            {PASS_LIMIT:.0%} of scheduled observations")
print()
print("Computed pass rates:")
print(f"  All scheduled observations:  {all_scheduled_rate:.4f}  ({all_scheduled_rate:.2%})  = {int(is_good.sum())}/{SCHEDULED}")
print(f"  Returned observations only:  {returned_only_rate:.4f}  ({returned_only_rate:.2%})  = {int(is_good.sum())}/{int(is_returned.sum())}")
print()

# --- Checks (explicit tests; asserts are silent on success, so we also print PASS) ---
# Test 1: The honest denominator (all scheduled) should FAIL the 95% pass limit.
assert all_scheduled_rate < PASS_LIMIT, (
    f"TEST 1 FAILED: expected all-scheduled rate < {PASS_LIMIT:.0%}, "
    f"got {all_scheduled_rate:.2%}"
)
print(
    f"TEST 1 PASS: all-scheduled rate {all_scheduled_rate:.2%} is below {PASS_LIMIT:.0%} "
    f"-> FAILS the acceptance criterion (correct decision)."
)

# Test 2: The returned-only denominator would PASS 95%, which is misleading here.
assert returned_only_rate >= PASS_LIMIT, (
    f"TEST 2 FAILED: expected returned-only rate >= {PASS_LIMIT:.0%}, "
    f"got {returned_only_rate:.2%}"
)
print(
    f"TEST 2 PASS: returned-only rate {returned_only_rate:.2%} is above {PASS_LIMIT:.0%} "
    f"-> would PASS if missing data were ignored (misleading)."
)

# Test 3: The two rates must differ because missing data exists.
assert not np.isclose(all_scheduled_rate, returned_only_rate), (
    "TEST 3 FAILED: rates should differ when missing data exists"
)
print("TEST 3 PASS: same data, different denominator -> different decision.")

# Combined compact assert (kept from original lab): useful as a single guard
# if this logic is refactored into a function later.
rates = [all_scheduled_rate, returned_only_rate]
assert rates[0] < PASS_LIMIT <= rates[1], (
    f"COMBINED TEST FAILED: expected all-scheduled < {PASS_LIMIT:.0%} <= returned-only, "
    f"got all_scheduled={rates[0]:.4f}, returned_only={rates[1]:.4f}"
)
print("COMBINED TEST PASS: all-scheduled < 95% <= returned-only.")

print()
print("Conclusion: use ALL scheduled observations as the denominator.")
print("Missing data is not free; define the pass limit before looking at results.")

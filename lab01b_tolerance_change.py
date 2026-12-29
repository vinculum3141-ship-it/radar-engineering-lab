"""
Lab 01b — Changing the acceptance limit after seeing results

What this lab demonstrates
--------------------------
The same measurement data can change from FAIL to PASS if you relax the
acceptance tolerance after seeing the results. This is why the acceptance
criterion (tolerance + denominator + pass limit) must be defined BEFORE
observing results, and recorded with the test report.

Companion to Lab 01 (same scenario, same 95% pass limit)
--------------------------------------------------------
We ran a range-measurement test with 100 scheduled observations.
Pass limit: >= 95% of ALL scheduled observations must be within tolerance.
Missing observations count as scheduled and do NOT count as passes.

Observed range errors (meters):
    94 observations at  +0.08 m
     1 observation  at  +0.25 m
     1 observation  at  -0.30 m
     4 observations     missing (NaN)

This script compares two tolerances:
    Part A (original):  |error| <= 0.20 m
    Part B (relaxed):   |error| <= 0.30 m

Expected lesson
---------------
Relaxing tolerance from 0.20 m to 0.30 m promotes +0.25 m AND -0.30 m from
"fail" to "pass" (the boundary is inclusive: |-0.30| == 0.30 <= 0.30).
Good count goes 94 -> 96, so:
    all-scheduled: 94/100 = 94.00% (FAIL) -> 96/100 = 96.00% (PASS)
    returned-only: 94/96  = 97.92%        -> 96/96  = 100.00%
Same physical data, different decision, only because the goalpost moved.
"""

import numpy as np

# --- Scenario parameters ---
SCHEDULED = 100
PASS_LIMIT = 0.95          # 95% of scheduled observations must pass
ORIGINAL_TOLERANCE_M = 0.20  # defined before results
RELAXED_TOLERANCE_M = 0.30   # only for demonstration (post-hoc change)

# --- Observed range errors (meters), with missing kept as NaN ---
errors_m = np.r_[
    np.full(94, 0.08),  # 94 good measurements
    0.25,               # 1 bad measurement at original tolerance
    -0.30,              # 1 bad measurement at original tolerance
    np.full(4, np.nan), # 4 missing measurements: no usable report
]


def evaluate_with_tolerance(errors_m, tolerance_m):
    """Evaluate identical range-error data against one tolerance."""
    errors_m = np.asarray(errors_m, dtype=float)
    is_returned = np.isfinite(errors_m)
    is_within_tolerance = np.abs(errors_m) <= tolerance_m
    is_good = is_returned & is_within_tolerance

    scheduled = len(errors_m)
    returned = int(is_returned.sum())
    missing = int((~is_returned).sum())
    good = int(is_good.sum())
    return {
        "tolerance_m": tolerance_m,
        "scheduled": scheduled,
        "returned": returned,
        "missing": missing,
        "good": good,
        "all_scheduled_rate": float(is_good.mean()),
        "returned_only_rate": float(is_good.sum() / is_returned.sum()),
    }


def print_report(label, result, pass_limit):
    """Print a human-readable report for one tolerance evaluation."""
    print(label)
    print("-" * len(label))
    print(f"  Tolerance (|error| <= ...):                 {result['tolerance_m']:.2f} m")
    print(f"  Scheduled observations:                     {result['scheduled']}")
    print(f"  Returned observations:                      {result['returned']}")
    print(f"  Missing observations:                       {result['missing']}")
    print(f"  Within tolerance:                           {result['good']}")
    print(f"  Pass limit (defined before results):        {pass_limit:.0%} of scheduled observations")
    print("  Computed pass rates:")
    print(
        f"    All scheduled observations:  {result['all_scheduled_rate']:.4f}  "
        f"({result['all_scheduled_rate']:.2%})  = {result['good']}/{result['scheduled']}"
    )
    print(
        f"    Returned observations only:  {result['returned_only_rate']:.4f}  "
        f"({result['returned_only_rate']:.2%})  = {result['good']}/{result['returned']}"
    )
    decision = "PASS" if result["all_scheduled_rate"] >= pass_limit else "FAIL"
    print(f"  Decision using ALL scheduled observations:  {decision}")
    print()


result_original = evaluate_with_tolerance(errors_m, ORIGINAL_TOLERANCE_M)
result_relaxed = evaluate_with_tolerance(errors_m, RELAXED_TOLERANCE_M)

print("Lab 01b: changing the acceptance limit after seeing results")
print("=" * 60)
print()
print_report("Part A — ORIGINAL tolerance (0.20 m)", result_original, PASS_LIMIT)
print_report("Part B — RELAXED tolerance (0.30 m, post-hoc demo)", result_relaxed, PASS_LIMIT)

# --- Checks (explicit tests; asserts are silent on success) ---
assert result_original["good"] == 94
assert np.isclose(result_original["all_scheduled_rate"], 0.94)
assert np.isclose(result_original["returned_only_rate"], 94 / 96)
assert result_original["all_scheduled_rate"] < PASS_LIMIT
print("TEST A PASS: original 0.20 m tolerance -> 94/100 = 94.00% -> FAIL (correct).")

assert result_relaxed["good"] == 96
assert np.isclose(result_relaxed["all_scheduled_rate"], 0.96)
assert np.isclose(result_relaxed["returned_only_rate"], 1.0)
assert result_relaxed["all_scheduled_rate"] >= PASS_LIMIT
print("TEST B PASS: relaxed 0.30 m tolerance -> 96/100 = 96.00% -> PASS (goalpost moved).")

assert result_relaxed["good"] > result_original["good"]
assert result_original["all_scheduled_rate"] < PASS_LIMIT <= result_relaxed["all_scheduled_rate"]
print("TEST C PASS: same data, same denominator, same pass limit -> opposite decision.")

# Compact combined guard (useful if refactored into a function later).
rates_original = [result_original["all_scheduled_rate"], result_original["returned_only_rate"]]
rates_relaxed = [result_relaxed["all_scheduled_rate"], result_relaxed["returned_only_rate"]]
assert rates_original[0] < PASS_LIMIT <= rates_original[1]
assert rates_relaxed[0] >= PASS_LIMIT and rates_relaxed[0] > rates_original[0]
print("COMBINED GUARD PASS: original fails with honest denominator; relaxed tolerance passes.")

print()
print("ACCEPTANCE WARNING: changing the tolerance after seeing the data is moving")
print("the goalpost. Define tolerance, denominator, and pass limit BEFORE the run,")
print("and report any later change as a new criterion with justification.")

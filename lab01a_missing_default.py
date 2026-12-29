"""
Lab 01a — Missing-data default trap (NaN replaced by 0.0)

What this lab demonstrates
--------------------------
A real pipeline bug: some hardware/software cannot represent NaN (missing data),
so missing values are replaced by 0 (or another default). If 0 happens to be an
in-tolerance "perfect" value, this silently inflates pass rates and can turn a
FAIL into a PASS without any real measurement improvement.

Companion to Lab 01 (same scenario, same acceptance criterion)
--------------------------------------------------------------
We ran a range-measurement test with 100 scheduled observations.
The acceptance criterion was defined BEFORE looking at the results:

    PASS if >= 95% of ALL scheduled observations have |range error| <= 0.20 m.
    Missing observations count as scheduled and do NOT count as passes.

Observed range errors (meters):
    94 observations at  +0.08 m   -> within tolerance (pass)
     1 observation  at  +0.25 m   -> outside tolerance (fail)
     1 observation  at  -0.30 m   -> outside tolerance (fail)
     4 observations     missing   -> no usable report (counted as not passing)

This script compares two cases:
    Part A (correct):  missing values are kept as NaN.
    Part B (bad):      missing values are replaced by 0.0 ("perfect" default).

Expected lesson
---------------
Same physical test, different data-quality handling -> opposite decision.
The "improvement" in Part B is fabricated data, not better measurement.
"""

import numpy as np


# --- Scenario parameters (given / defined before looking at results) ---
SCHEDULED = 100
PASS_LIMIT = 0.95      # 95% of scheduled observations must pass
TOLERANCE_M = 0.20     # acceptable absolute range error in meters


def evaluate_range_errors(errors_m, tolerance_m):
    """Evaluate one scheduled range-error test.

    Parameters
    ----------
    errors_m : array-like
        Range error for each scheduled observation (meters). Use np.nan for
        missing observations (no usable report).
    tolerance_m : float
        Acceptance tolerance in meters; pass means |error| <= tolerance.

    Returns
    -------
    dict
        Counts and pass rates used by the report/tests.
    """
    # np.asarray makes sure we work with a NumPy array (supports vectorized ops).
    errors_m = np.asarray(errors_m, dtype=float)

    # np.isfinite(x) is True for normal numbers and False for NaN/inf.
    is_returned = np.isfinite(errors_m)
    # np.abs(x) gives absolute value (distance from zero error).
    is_within_tolerance = np.abs(errors_m) <= tolerance_m
    # "&" combines boolean conditions element-by-element.
    is_good = is_returned & is_within_tolerance

    scheduled = len(errors_m)
    returned = int(is_returned.sum())
    missing = int((~is_returned).sum())
    good = int(is_good.sum())

    # .mean() on booleans treats True=1, False=0 -> fraction of scheduled passes.
    all_scheduled_rate = float(is_good.mean())
    # Returned-only rate ignores missing rows entirely (this is the trap).
    returned_only_rate = float(is_good.sum() / is_returned.sum())

    return {
        "scheduled": scheduled,
        "returned": returned,
        "missing": missing,
        "good": good,
        "all_scheduled_rate": all_scheduled_rate,
        "returned_only_rate": returned_only_rate,
    }


def print_report(label, result, pass_limit, tolerance_m):
    """Print a human-readable report for one evaluation."""
    print(label)
    print("-" * len(label))
    print(f"  Scheduled observations:                     {result['scheduled']}")
    print(f"  Returned observations:                      {result['returned']}")
    print(f"  Missing observations:                       {result['missing']}")
    print(f"  Within tolerance (|error| <= {tolerance_m:.2f} m):         {result['good']}")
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


# --- Part A: correct handling (missing stays missing) ---
errors_a_missing_as_nan = np.r_[
    np.full(94, 0.08),  # 94 good measurements: within +/-0.20 m
    0.25,               # 1 bad measurement: too high
    -0.30,              # 1 bad measurement: too low
    np.full(4, np.nan), # 4 missing measurements: no usable report
]

# --- Part B: bad default handling (missing replaced by 0.0) ---
# This simulates a pipeline/hardware path that cannot represent NaN and uses
# 0.0 as a default. 0.0 looks like a perfect in-tolerance measurement.
errors_b_missing_as_zero = np.r_[
    np.full(94, 0.08),  # same 94 good measurements
    0.25,               # same bad measurement
    -0.30,              # same bad measurement
    np.full(4, 0.0),    # fabricated "perfect" values instead of missing
]

result_a = evaluate_range_errors(errors_a_missing_as_nan, TOLERANCE_M)
result_b = evaluate_range_errors(errors_b_missing_as_zero, TOLERANCE_M)

print("Lab 01a: missing-data default trap (NaN replaced by 0.0)")
print("=" * 60)
print()
print_report("Part A — CORRECT: missing values kept as NaN", result_a, PASS_LIMIT, TOLERANCE_M)
print_report("Part B — BAD DEFAULT: missing values replaced by 0.0", result_b, PASS_LIMIT, TOLERANCE_M)

# --- Checks (explicit tests; asserts are silent on success, so we also print PASS) ---

# Part A: honest result.
assert result_a["missing"] == 4, f"TEST A1 FAILED: expected 4 missing, got {result_a['missing']}"
assert np.isclose(result_a["all_scheduled_rate"], 0.94), (
    f"TEST A2 FAILED: expected 94.00% all-scheduled, got {result_a['all_scheduled_rate']:.2%}"
)
assert np.isclose(result_a["returned_only_rate"], 94 / 96), (
    f"TEST A3 FAILED: expected 97.92% returned-only, got {result_a['returned_only_rate']:.2%}"
)
assert result_a["all_scheduled_rate"] < PASS_LIMIT, "TEST A4 FAILED: Part A should fail 95% limit"
print("TEST A PASS: Part A keeps missing data visible and FAILS the 95% limit (correct).")

# Part B: fabricated "pass".
assert result_b["missing"] == 0, f"TEST B1 FAILED: expected 0 missing after substitution, got {result_b['missing']}"
assert np.isclose(result_b["all_scheduled_rate"], 0.98), (
    f"TEST B2 FAILED: expected 98.00% all-scheduled after substitution, got {result_b['all_scheduled_rate']:.2%}"
)
assert result_b["all_scheduled_rate"] >= PASS_LIMIT, "TEST B3 FAILED: Part B should pass after fabrication"
print("TEST B PASS: Part B shows 98.00% pass rate after replacing missing with 0.0 (fabricated).")

# The key contrast: same physical observations, opposite decision.
assert result_b["all_scheduled_rate"] > result_a["all_scheduled_rate"], (
    "TEST C1 FAILED: substituted data should inflate the pass rate"
)
assert result_a["all_scheduled_rate"] < PASS_LIMIT <= result_b["all_scheduled_rate"], (
    "TEST C2 FAILED: expected Part A to fail and Part B to pass the 95% limit"
)
print("TEST C PASS: same physical test, different data handling -> opposite PASS/FAIL decision.")

# Compact combined guard (kept for refactoring into functions later).
rates_a = [result_a["all_scheduled_rate"], result_a["returned_only_rate"]]
rates_b = [result_b["all_scheduled_rate"], result_b["returned_only_rate"]]
assert rates_a[0] < PASS_LIMIT <= rates_a[1], (
    f"COMBINED GUARD A FAILED: expected all-scheduled < {PASS_LIMIT:.0%} <= returned-only, got {rates_a}"
)
assert rates_b[0] >= PASS_LIMIT and rates_b[1] >= PASS_LIMIT and rates_b[0] > rates_a[0], (
    f"COMBINED GUARD B FAILED: expected fabricated pass rates >= {PASS_LIMIT:.0%}, got {rates_b}"
)
print("COMBINED GUARD PASS: Part A shows the honest denominator trap; Part B shows fabricated improvement.")

print()
print("DATA QUALITY WARNING: replacing missing values with 0.0 made the metric look better,")
print("but no measurement improved. Missing must remain missing (NaN/null/flag),")
print("and the acceptance criterion must define how missing observations are counted.")

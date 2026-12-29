"""
Lab 01c — Adding 2 more missing observations: availability drops

What this lab demonstrates
--------------------------
Adding missing observations (without changing any returned measurements) lowers
availability and lowers the pass rate over ALL scheduled observations, while
the returned-only rate stays identical.

This separates two ideas that are easy to confuse:
    availability = how many scheduled observations produced a usable report
    conditional accuracy = among the reports that came back, how many passed

Companion to Lab 01 (same acceptance criterion)
------------------------------------------------
PASS if >= 95% of ALL scheduled observations have |range error| <= 0.20 m.
Missing observations count as scheduled and do NOT count as passes.

Two runs:
    Part A (baseline):  94 good, 2 out-of-tolerance, 4 missing  = 100 scheduled
    Part B (+2 missing): 94 good, 2 out-of-tolerance, 6 missing = 102 scheduled

Expected lesson
---------------
The returned measurements are byte-for-byte identical in both runs, so the
returned-only rate stays 94/96 = 97.92%. But the honest all-scheduled rate
drops from 94/100 = 94.00% to 94/102 = 92.16%. More missing data makes the
system less available; ignoring missing data hides that completely.
"""

import numpy as np

# --- Scenario parameters ---
PASS_LIMIT = 0.95      # 95% of scheduled observations must pass
TOLERANCE_M = 0.20     # acceptable absolute range error in meters


def evaluate_range_errors(errors_m, tolerance_m):
    """Evaluate one scheduled range-error test. Use np.nan for missing."""
    errors_m = np.asarray(errors_m, dtype=float)
    is_returned = np.isfinite(errors_m)
    is_within_tolerance = np.abs(errors_m) <= tolerance_m
    is_good = is_returned & is_within_tolerance

    scheduled = len(errors_m)
    returned = int(is_returned.sum())
    missing = int((~is_returned).sum())
    good = int(is_good.sum())
    return {
        "scheduled": scheduled,
        "returned": returned,
        "missing": missing,
        "good": good,
        "all_scheduled_rate": float(is_good.mean()),
        "returned_only_rate": float(is_good.sum() / is_returned.sum()),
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


# --- Part A: baseline (same as Lab 01) ---
errors_baseline = np.r_[
    np.full(94, 0.08),  # 94 good measurements
    0.25,               # 1 bad measurement
    -0.30,              # 1 bad measurement
    np.full(4, np.nan), # 4 missing measurements
]

# --- Part B: add 2 more missing observations (same returned measurements) ---
errors_more_missing = np.r_[
    np.full(94, 0.08),  # same 94 good measurements
    0.25,               # same bad measurement
    -0.30,              # same bad measurement
    np.full(6, np.nan), # now 6 missing measurements (was 4)
]

result_a = evaluate_range_errors(errors_baseline, TOLERANCE_M)
result_b = evaluate_range_errors(errors_more_missing, TOLERANCE_M)

print("Lab 01c: adding 2 more missing observations (availability drop)")
print("=" * 64)
print()
print_report("Part A — BASELINE (4 missing / 100 scheduled)", result_a, PASS_LIMIT, TOLERANCE_M)
print_report("Part B — +2 MISSING (6 missing / 102 scheduled)", result_b, PASS_LIMIT, TOLERANCE_M)

# --- Checks (explicit tests; asserts are silent on success) ---
assert result_a["scheduled"] == 100 and result_a["missing"] == 4
assert np.isclose(result_a["all_scheduled_rate"], 0.94)
assert np.isclose(result_a["returned_only_rate"], 94 / 96)
print("TEST A PASS: baseline = 94/100 = 94.00% all-scheduled, 94/96 = 97.92% returned-only.")

assert result_b["scheduled"] == 102 and result_b["missing"] == 6
assert np.isclose(result_b["all_scheduled_rate"], 94 / 102)
assert np.isclose(result_b["returned_only_rate"], 94 / 96)
print("TEST B PASS: +2 missing = 94/102 = 92.16% all-scheduled, 94/96 = 97.92% returned-only.")

assert result_b["all_scheduled_rate"] < result_a["all_scheduled_rate"]
assert np.isclose(result_b["returned_only_rate"], result_a["returned_only_rate"])
print("TEST C PASS: availability-aware rate drops; returned-only rate is unchanged.")

# Compact combined guard (useful if refactored into a function later).
rates_a = [result_a["all_scheduled_rate"], result_a["returned_only_rate"]]
rates_b = [result_b["all_scheduled_rate"], result_b["returned_only_rate"]]
assert rates_a[0] < PASS_LIMIT <= rates_a[1]
assert rates_b[0] < rates_a[0] < PASS_LIMIT <= rates_b[1]
print("COMBINED GUARD PASS: both fail 95%, but honest rate degrades as missing grows.")

print()
print("AVAILABILITY WARNING: returned-only accuracy can stay high while the")
print("system becomes less available. Report availability separately from")
print("conditional accuracy, and count missing scheduled observations honestly.")

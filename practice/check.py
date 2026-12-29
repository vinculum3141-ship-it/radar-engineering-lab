r"""`practice/check.py` validates two implementations without producing teaching plots or simulations.

## Quick start

Prerequisites: Python 3 and NumPy installed in the active environment. From the
repository root, run:

    python3 practice/check.py              # Check the learner exercises
    python3 practice/check.py --reference  # Check the reference solutions
    python3 practice/check.py --report     # Run all checks with a summary
    python3 practice/check.py --reference --report  # Report on the reference

The optional report mode includes extra examples, reports unfinished functions
without a traceback, and continues through all checks. It exits with a nonzero
status if any check fails or is unfinished. Without `--report`, the original
first-failure behaviour is unchanged.

## Objective

It checks:

1. **Range resolution**

```python
range_resolution(150e6) ≈ 0.9993081933
```

This is the ideal monostatic range separation:

$$
\Delta R = \frac{c}{2B}
$$

For $B = 150$ MHz, the result is approximately one metre.

2. **Cell-averaging CFAR threshold**

```python
ca_threshold(
    [1, 2, 99, 99, 99, 3, 4],
    index=3,
    guard=1,
    training=2,
    pfa=1/16
)
≈ 10
```

This example checks that the threshold calculation:

- Excludes the cell under test.
- Excludes nearby guard cells.
- Uses surrounding training cells to estimate the noise level.
- Produces a threshold based on the requested false-alarm probability.

In this example, the middle `99` is the cell under test, and the two adjacent
`99`s are guard cells. The training cells are `[1, 2, 3, 4]`, with a mean of
2.5. For four training cells and pfa = 1/16, the threshold multiplier is 4,
so the expected threshold is 4 × 2.5 = 10.

The CFAR multiplier assumes independent, exponentially distributed noise-power
samples. This single example is a sanity check, not proof that the calculation
works for all inputs; it checks a threshold calculation, not a complete detector.

## How it uses the repository

By default, it imports the unfinished functions from `practice/tasks.py`:

```python
from tasks import range_resolution, ca_threshold
```

With `--reference`, it instead imports the reference implementations from `practice/solutions.py`:

```python
python3 practice/check.py --reference
```

The first mode is intended for learner exercises. The second provides a known-good implementation for self-checking.

It uses NumPy’s `isclose` rather than exact equality because floating-point calculations can differ slightly between environments.

The default run currently reaches `NotImplementedError` because `ca_threshold`
in `tasks.py` is an exercise. The reference run should print "Both checks
passed". A failed assertion stops the script at the first failing check. Python
disables `assert` checks when run with optimization (for example, `python -O`).

## Connection to the rest of the course

- `tasks.py` contains the exercise functions.
- `solutions.py` contains the reference implementations.
- `radar-engineering-worked-manual.md` explains the underlying range-resolution and CFAR concepts.
- `START-HERE.md` schedules these exercises.
- `lab03.py`–`lab05.py` demonstrate related receiver, delay, pulse-compression, and FMCW concepts.
- `lab07.py` performs broader detection and CFAR-related experimentation.

The small script acts as an automated **sanity check**: it confirms that the learner’s implementations satisfy selected equations before using the ideas in larger simulations.
"""

import sys,numpy as np
# Select the reference solutions only when explicitly requested.
if '--reference' in sys.argv:
    from solutions import range_resolution,ca_threshold
else:
    from tasks import range_resolution,ca_threshold

# Report mode checks each example independently while preserving the original
# first-failure behaviour for runs without --report.
if '--report' in sys.argv:
    checks = (
        ("Range resolution, 150 MHz", range_resolution, (150e6,), .9993081933),
        ("Range resolution, 300 MHz", range_resolution, (300e6,), .4996540967),
        ("CA-CFAR threshold, baseline", ca_threshold,
         ([1, 2, 99, 99, 99, 3, 4], 3, 1, 2, 1/16), 10),
        ("CA-CFAR threshold, doubled training power", ca_threshold,
         ([2, 4, 99, 99, 99, 6, 8], 3, 1, 2, 1/16), 20),
    )
    passed = 0
    for label, function, args, expected in checks:
        try:
            actual = function(*args)
            if np.isclose(actual, expected):
                print(f"PASS: {label} (got {actual:.6g})")
                passed += 1
            else:
                print(f"FAIL: {label} (expected {expected:.6g}, got {actual})")
        except NotImplementedError as exc:
            print(f"NOT IMPLEMENTED: {label} ({exc})")
        except Exception as exc:
            print(f"ERROR: {label} ({type(exc).__name__}: {exc})")
    print(f"Summary: {passed}/{len(checks)} checks passed")
    sys.exit(0 if passed == len(checks) else 1)

# Check ideal range resolution for a 150 MHz bandwidth.
assert np.isclose(range_resolution(150e6),.9993081933), "Range resolution should be approximately 0.9993 m"

# Check the CA-CFAR threshold using two training cells and one guard cell per side.
assert np.isclose(ca_threshold([1,2,99,99,99,3,4],3,1,2,1/16),10), "CA-CFAR threshold should be 10"
print('Both checks passed')

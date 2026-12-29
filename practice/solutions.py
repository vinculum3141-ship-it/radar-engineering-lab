"""Reference answers for the range-resolution and CA-CFAR exercises.

Attempt the functions in tasks.py before consulting these examples. From the
repository root, use `.venv/bin/python practice/check.py --reference` to run the
original checks, or add `--report` for the extended individual results.
The checker requires Python 3 and NumPy.
"""

import numpy as np


def range_resolution(bandwidth_hz, c=299_792_458.):
    """Return nominal monostatic range resolution c/(2B), in metres.

    Equation: delta_R = c / (2 * B)

    Here delta_R is the nominal range-resolution scale in metres, c is the
    propagation speed in metres/second, and B is the bandwidth in hertz.
    bandwidth_hz is the effective waveform bandwidth in hertz; c is propagation
    speed in metres per second and defaults to the vacuum speed of light. This
    nominal scale is not a guarantee of accuracy or target separability under
    arbitrary waveform, window, noise or target conditions.

    Raises ValueError for non-positive bandwidth. Other inputs, including c,
    are not comprehensively validated.
    """
    if bandwidth_hz <= 0:
        raise ValueError
    return c / (2 * bandwidth_hz)


def ca_threshold(samples, index, guard, training, pfa):
    """Return an interior-cell CA-CFAR threshold in linear power units.

    Equations: N = 2 * training
               alpha = N * (pfa ** (-1 / N) - 1)
               threshold = alpha * mean(training powers)

    N is the total number of training cells on both sides, alpha is the
    dimensionless threshold multiplier, and pfa is the desired per-cell
    false-alarm probability. The mean excludes the cell under test and guards.

    samples is a one-dimensional sequence of linear power, index identifies the
    cell under test, and guard and training specify cell counts *per side*.
    pfa is the desired per-cell false-alarm probability, strictly between 0 and
    1. The input must provide the full guard and training window on both sides.

    The scale factor assumes independent exponentially distributed noise-power
    samples, including an independent cell under test, with a common mean. The
    function calculates a threshold; it does not decide whether a target exists.
    It checks pfa, counts and window bounds, but does not comprehensively
    validate dimensionality, integer indices, finite values or non-negative power.
    """
    x = np.asarray(samples, float)
    if not (0 < pfa < 1 and training > 0 and guard >= 0
            and guard + training <= index < len(x) - guard - training):
        raise ValueError

    # Offsets begin beyond the guard cells and select training cells on each side.
    d = np.arange(guard + 1, guard + training + 1)
    n = 2 * training
    # For N independent exponential training powers, alpha = N*(pfa**(-1/N)-1).
    return n * (pfa ** (-1 / n) - 1) * np.mean(np.r_[x[index - d], x[index + d]])

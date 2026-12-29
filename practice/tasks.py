"""Learner exercises for range resolution and cell-averaging CFAR.

Attempt these functions before consulting solutions.py. From the repository
root, run `.venv/bin/python practice/check.py --report` to see individual
results. Add `--reference` to check the reference implementations instead.
The checker requires Python 3 and NumPy.

range_resolution is already implemented; ca_threshold is intentionally left
for the learner. The checker reports unfinished exercises and returns a nonzero
exit status, so a partial result is expected until the CFAR task is completed.
"""


def range_resolution(bandwidth_hz, c=299_792_458.):
    """Ideal monostatic range resolution from effective waveform bandwidth.

    A round trip takes tau = 2R/c, so two reflectors separated by delta_R are
    separated by 2*delta_R/c in delay. A waveform of bandwidth B has a nominal
    compressed pulse width near 1/B, giving delta_R = c/(2B).

    bandwidth_hz is B in hertz; c is propagation speed in metres per second.
    The result is a nominal separation in metres, not a guarantee of accuracy
    or of resolving every pair of targets. This learner implementation does not
    validate its inputs; use a positive bandwidth and an appropriate speed.
    """
    return c / (2 * bandwidth_hz)


def ca_threshold(samples, index, guard, training, pfa):
    """Exercise: calculate a 1D CA-CFAR threshold for an interior cell.

    samples contains linear power values, not dB. index is the cell under test;
    guard and training are the numbers of cells on *each* side. Exclude the
    cell under test and the guard cells when estimating background power. pfa
    is the desired per-cell false-alarm probability, strictly between 0 and 1.

    Return a threshold in the same linear power units as samples. Assume a full
    window fits on both sides and independent, equal-mean exponential noise
    powers, including an independent cell under test. Derive a multiplier for
    the total number of training cells and apply it to their mean. A threshold
    alone is not a detection or occupancy decision.

    Example window, with index=3, guard=1 and training=2:
        [1, 2, 99, 99, 99, 3, 4]
         train  guard CUT guard  train
    The training powers are 1, 2, 3 and 4; the other cells are excluded.

    This is intentionally unfinished. Consult the reference only after trying
    the exercise, and consider validation and edge handling as further work.
    """
    raise NotImplementedError("Exclude the guard cells and calculate the threshold")

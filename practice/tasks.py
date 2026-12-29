"""Implement the function without calling the reference limits method."""
def range_resolution(bandwidth_hz, c=299_792_458.):
    """Ideal monostatic range resolution from effective waveform bandwidth.

    A round trip takes tau = 2R/c, so two reflectors separated by delta_R are
    separated by 2*delta_R/c in delay. A waveform of bandwidth B has a nominal
    compressed pulse width near 1/B, giving delta_R = c/(2B).
    """
    return c / (2 * bandwidth_hz)
"""Implement a 1D cell-averaging detector for interior cells."""
def ca_threshold(samples, index, guard, training, pfa):
    raise NotImplementedError("Exclude the guard cells and calculate the threshold")

import sys,numpy as np
if '--reference' in sys.argv:
    from solutions import range_resolution,ca_threshold
else:
    from tasks import range_resolution,ca_threshold
assert np.isclose(range_resolution(150e6),.9993081933)
assert np.isclose(ca_threshold([1,2,99,99,99,3,4],3,1,2,1/16),10)
print('Both checks passed')

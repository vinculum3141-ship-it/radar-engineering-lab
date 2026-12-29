import numpy as np
t = np.arange(1,11)/10
radar = 5+2*t+.03
tr = np.r_[0., t+.05]
ref = 5+2*tr
naive = radar-ref[1:]
aligned = radar-np.interp(t,tr,ref)
print("Mean residuals (m)", np.round([naive.mean(), aligned.mean()], 3))
assert np.allclose(aligned, .03)

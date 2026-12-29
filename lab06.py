import numpy as np
m = np.arange(8)
angles = np.arange(-90, 91)
A = np.exp(1j*np.pi*np.sin(np.deg2rad(angles[:,None]))*m)
x = np.exp(1j*np.pi*.5*m)
def bearing(samples):
    return int(angles[np.argmax(abs(A.conj() @ samples)**2)])
pair = [bearing(x), bearing(x[::-1])]
print("Forward and reversed (deg)", pair)
assert pair == [30, -30]

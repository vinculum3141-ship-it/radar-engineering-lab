import numpy as np
rng = np.random.default_rng(31)
c, S, fs, T, lam = 3e8, 2e12, 2e6, 100e-6, .005
n, k, m = np.ogrid[:100, :64, :8]
phase = 2*np.pi*(200e3*n/fs + 625*k*T + .25*m)
x = np.exp(1j*phase)
x += .25*(rng.normal(size=x.shape)+1j*rng.normal(size=x.shape))
rd = np.fft.fft2(x, axes=(0,1))/(100*64)
power = np.mean(abs(rd)**2, axis=2)
i, j = np.unravel_index(power.argmax(), power.shape)
fb = np.fft.fftfreq(100, 1/fs)[i]
fd = np.fft.fftfreq(64, T)[j]
spatial = rd[i,j,:]
step = np.angle(np.vdot(spatial[:-1], spatial[1:]))
est = [c*fb/(2*S), lam*fd/2, np.rad2deg(np.arcsin(step/np.pi))]
print("Bins", int(i), int(j))
print("Range (m), speed (m/s), angle (deg)", np.round(est,4))
assert np.all(np.abs(np.array(est)-[15,1.5625,30]) < [.01,.001,.2])

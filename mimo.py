"""One moving reflector. Synthetic complex dechirped samples, positive speed = positive phase rate."""
import numpy as np
c, fc, B = 3e8, 24e9, 300e6
lam = c/fc
N, M, T = 128, 32, 100e-6  # samples, cycles per transmitter, slot spacing
R, theta = 12., 20.
dv = lam/(2*M*2*T)
def capture(k=10, spacing=4, ramp=0., seed=42):
    # Dimension order: cycle, transmitter slot, receiver, fast sample.
    m,t,r,n = np.ogrid[:M,:2,:4,:N]
    p = spacing*t+r  # half-wavelength units
    cycles = 2*R*B/c*n/N + k/(2*M)*(2*m+t)
    phase = 2*np.pi*cycles + np.pi*p*np.sin(np.deg2rad(theta)) + ramp*r
    rng = np.random.default_rng(seed)
    return np.exp(1j*phase)+.25*(rng.normal(size=phase.shape)+1j*rng.normal(size=phase.shape))
def estimate(x, spacing=4, compensate=True, calibration=0., reverse=False):
    # Keep transmitter slots separate. Shift only the signed Doppler dimension.
    z = np.fft.fftshift(np.fft.fft2(x,axes=(0,3)), axes=0)
    power = (abs(z)**2).sum(axis=(1,2))
    i,j = np.unravel_index(power.argmax(), power.shape)
    k = i-M//2
    snapshot = z[i,:,:,j].copy()
    if compensate:
        snapshot[1] *= np.exp(-1j*np.pi*k/M)
    snapshot *= np.exp(-1j*calibration*np.arange(4))
    if reverse:
        snapshot = snapshot[:,::-1]
    positions = (spacing*np.arange(2)[:,None]+np.arange(4)).ravel()
    grid = np.linspace(-75,75,1501)
    steering = np.exp(1j*np.pi*np.outer(np.sin(np.deg2rad(grid)),positions))
    response = abs(steering.conj() @ snapshot.ravel())**2
    return np.array([j*c/(2*B),k*dv,grid[response.argmax()]])
if __name__ == '__main__':
    print("case                       m     m/s     degrees")
    for k in (0,10,-10):
        x = capture(k)
        for flag in (False,True):
            y = estimate(x,compensate=flag)
            print(f"k={k:3} corrected={str(flag):5}", np.round(y,4))
            if flag:
                assert np.allclose(y,[R,k*dv,theta],atol=.11)
    for label, y in [
        ("rx phase ramp",estimate(capture(ramp=.5))),
        ("known ramp removed",estimate(capture(ramp=.5),calibration=.5)),
        ("reversed rx",estimate(capture(),reverse=True)),
        ("wrong geometry",estimate(capture(spacing=1))),
        ("matched geometry",estimate(capture(spacing=1),spacing=1)),
        ("aliased k=20",estimate(capture(20)))]:
        print(label.ljust(21),np.round(y,4))
    assert estimate(capture(20))[1] < 0

"""Fill these three expressions. Run with python3 starter.py."""
from mimo import capture, np, M, dv
x = capture()
tx = np.array([0,4])[:,None]
rx = np.arange(4)[None,:]
p = ...  # sum positions, then flatten
assert np.array_equal(p,np.arange(8))
z = np.fft.fftshift(np.fft.fft2(x,axes=(0,3)),axes=0)
i,j = np.unravel_index((abs(z)**2).sum(axis=(1,2)).argmax(),(M,128))
k=i-M//2
s=z[i,:,:,j].copy()
s[1] *= ...  # remove the motion phase
a=np.linspace(-75,75,1501)
A=np.exp(1j*np.pi*np.outer(np.sin(np.deg2rad(a)),p))
power = ...  # squared magnitude of complex spatial inner product
print(j,k,k*dv,a[power.argmax()])
assert j==24 and k==10 and abs(a[power.argmax()]-20)<.11

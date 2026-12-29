import numpy as np
rng = np.random.default_rng(42)
N, M, p = 16, 100_000, .001
alpha = N*(p**(-1/N)-1)
train = rng.exponential(size=(M,N))
cut = rng.exponential(size=M)
threshold = alpha*train.mean(axis=1)
count = int((cut > threshold).sum())
sd = np.sqrt(M*p*(1-p))
print("Scale, false alarms, expected SD", round(alpha,3), count, round(sd,2))
print("Target pass fractions", round((12>threshold).mean(),3),
      round((12>threshold+alpha*30/N).mean(),3))
assert abs(count-M*p) < 5*sd
K = 4/(4+1)
print("Updated position (m)", 10+K*(11-10))

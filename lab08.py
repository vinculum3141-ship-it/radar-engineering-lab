import numpy as np
frame = np.empty((8,128,256), dtype=np.complex64)
finish = 0
for arrival in range(0,2000,20):
    finish = max(finish, arrival) + 22
print("MiB per frame", frame.nbytes/2**20)
print("Backlog at 2 s (ms)", finish-2000)
print("Last latency (ms)", finish-arrival)
assert frame.nbytes == 2**21 and finish == 2200

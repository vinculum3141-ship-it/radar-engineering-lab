# Why does a cart appear to turn when it moves?
A controlled experiment with two alternating transmitters and four simultaneous receivers. This is a deliberately simplified numerical example. No claim about Neways operating frequency, hardware or use case.

## 1 | Work out the geometry
Assume a coherent colocated array, a single far-field reflector, identical elements, constant radial speed and a narrowband spatial model. The projected path differences add on transmit and receive. In units of half a wavelength the response is exp(jπ(tx+rx)sin θ) under our chosen sign convention. Using Tx [0,4] and Rx [0,1,2,3] gives contiguous coordinates 0 through 7. With Tx [0,1] the second group overlaps and only five positions remain. Draw both. Duplicate measurements may help noise averaging but do not extend aperture.

## 2 | Derive the cube and implement
The model starts after dechirping. Use c=300 million m/s, carrier 24 GHz, λ=12.5 mm, bandwidth 300 MHz, ramp 80 μs and slot T=100 μs. With N=128 fast samples, 32 cycles M, two slots per cycle and four receivers, shape is (32,2,4,128). A full frame lasts 6.4 ms. Fast sample n measures beat phase, cycle m measures motion, transmitter t selects a slot and receiver r selects a channel.

In cycles, the synthetic phase is

    (2RB/c)n/N + (k/(2M))(2m+t) + (4t+r)sin(θ)/2

Multiply by 2π before using the complex exponential. The first term follows by sampling slope × delay over the ramp. The second follows because fD=k/(2MT) and sample time is (2m+t)T. Positive speed means positive phase rate here. Complex Gaussian noise is added independently. Apply FFTs over axes 0 and 3. Sum powers across channels only to locate the strongest cell. Preserve the complex values there for angle. This peak picker is not a detector with controlled false alarm probability.

Range bin width is 0.5 m. The per-transmitter interval is 2T. Doppler spacing is 156.25 Hz, velocity spacing 0.9765625 m/s and the principal velocity interval is [−15.625,15.625) m/s. At k=10 expect bin 24 in range and index 26 after shifting Doppler. Slot 1 is late by T, so remove 2π fD T = πk/M radians before combining. Scan using the conjugated steering vectors. A 0.1° scan step says nothing by itself about resolving two reflectors.

Fill starter.py and run it. Then run mimo.py. The three expressions in order are
```python
(tx+rx).ravel()
np.exp(-1j*np.pi*k/M)
abs(A.conj() @ s.ravel())**2
```

## 3 | Challenge your explanation
Before opening results.txt, predict each result. Change one variable at a time. Repeat with a different seed.

| Experiment | Observation for supplied seed | Inference |
|---|---|---|
| Stationary | 20° both ways | No motion phase to correct |
| k=10 and −10 | 23.7° and 16.4° before, 20° after | Bias changes sign with motion |
| Receiver ramp 0.5 rad per element | 22.4°, then 20° with known inverse | Motion correction alone cannot remove channel error |
| Reverse receiver order within each group | −11.7° | Check channel mapping before fitting offsets |
| Tx spacing 1 processed as 4 | 31.7°, then 20° with matching geometry | Correct geometry matters even with a strong peak |
| k=20 | True +19.53125 m/s folds to −11.71875 m/s and angle becomes 32° | A 32-bin ambiguity leaves a π inter-slot phase error |

**Independent extension** — Set k=6.4. Predict the nearest bin, compute residual phase π(6.4−6)/32 and report the angular error. Repeat at zero speed with a calibration error. Explain which test distinguishes the faults. Keep your modified script and actual outputs.

**Limitations** — Exact-bin cases favour the processor. No within-ramp Doppler, range migration, absolute power budget, coupling, phase noise, multipath, hardware validation or competing targets. At k=10 displacement per frame is about 6.25 cm versus a 50 cm range bin. The 1.56 kHz Doppler term omitted in fast time would be 0.125 of a 12.5 kHz bin. An exact recovered range in this model cannot establish real accuracy.

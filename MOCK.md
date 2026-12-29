# One hour | First technical conversation
Use a timer. Cover the key. Start with a direct answer, then give one physical explanation and one test. Let the interviewer choose whether to go deeper.

**0–5 min** — Introduce yourself in 60–90 seconds. Then answer “Which parts of active radar have you personally built?” Distinguish your local project, supplied exercises and professional systems. Mention only work actually completed.

**5–15 min** — Draw a real KAT-7 test. What was injected? Which instrument measured what? Where did you compare the result? What could that test miss? Follow with a SKA-Low integration decision and name your share of it.

**15–28 min**
1. Received power falls 6 dB when distance doubles. What do you check before accepting the measurement?
2. Which changes improve resolution in range, speed and angle? What does zero padding do?
3. A pulse has good timing but distorted amplitude. How do you separate clipping from a constant gain error?
4. When would you compare pulsed and FMCW options differently? What does a stationary return look like after dechirping?

**28–41 min**
5. Draw a two-by-four virtual array. Give a counterexample to eight independent positions.
6. Range looks right and bearing shifts with speed. Propose a discriminating experiment.
7. A perfectly corrected model gives the wrong angle at high speed. Why?
8. After removing stationary clutter the strongest peak moves to a distant cell. Is that a person?

**41–55 min**
9. A detector calibrated in uniform noise misses a weak cart beside a strong one. What do you inspect?
10. A frame arrives every 6.4 ms but processing takes 8 ms on one serial worker. Will buffering solve it?
11. How would you divide a receiver pipeline between programmable logic and software? How would you verify arithmetic?
12. Two units disagree after warming up. Build an investigation and a production check.

**55–60 min** — Ask which subsystem the senior engineer would own and what measurement or integration problem they would tackle first. Ask how modelling, hardware and validation teams divide responsibility.

---
## Answer key
1. For a fixed point reflector in free-space monostatic geometry expect about −12 dB. Verify power versus voltage conventions, gain control, actual range, target aspect, multipath and noise subtraction before blaming the model.
2. Increase usable bandwidth, coherent duration and projected aperture respectively. Padding interpolates the sampled spectrum. Test with two close returns, not a single fine-grid peak.
3. Sweep level. Constant gain preserves slope in dB. Compression flattens it. Inspect raw codes and spectra, then attenuate upstream to isolate the stage.
4. Ask about minimum range, leakage, peak power, ambiguity, linearity and duty cycle. A stationary delayed chirp produces a beat tone at Sτ and zero slow-time Doppler. Pulsed echoes use delay, with switching recovery potentially obscuring close returns.
5. Sum Tx and Rx coordinates. [0,1] plus [0,1,2,3] gives five distinct positions. Distinguish geometry from channel separability and coherence.
6. Use stationary and opposite signed speeds at the same angle. A sign-dependent bias suggests slot timing. Compare inter-group phase against 2πfD T, then check held-out speeds.
7. Per-transmitter sampling can alias the phase rate. The wrong Doppler branch leaves a phase discontinuity. Check against known motion or a second interval.
8. There is always a largest noise bin. Check absolute power, local background, persistence and reference labels. Slow-time subtraction may suppress stationary people too.
9. Inspect guard and training cells for leakage and masking. Change guard width or compare ordered statistics. Recheck both false alarms and detection on independent scenes.
10. Arrival 156.25 frames/s exceeds 125 frames/s. The queue grows by 31.25 frames/s. Profile copies and computation, parallelise where possible and measure worst-case latency and drops.
11. Start from timing and data movement. Consider deterministic streaming near the ADC and flexible decisions on CPU. Compare quantised outputs to a floating reference using boundary values, saturation cases and recorded vectors.
12. Control input, fixture and clock. Swap channels and repeat a temperature sweep. Log gain and phase against temperature, calibration version and unit ID. Validate the correction on separate runs. Establish limits with measurement uncertainty and a reference unit.

**Professional opening to adapt** — “My background is in radio astronomy instrumentation and scientific software. On KAT-7 I verified correlator hardware in the laboratory using signal generators and spectrum analysers. On SKA-Low I led integration work. The strongest overlap with radar is in coherent reception, timing, calibration and proving that a processing chain behaves as expected. I can walk you through a measurement I was responsible for and how I would adapt that test to active sensing.”

**Score** — Give each answer 0 for wrong or unsupported, 1 for a sound principle, 2 for a sound principle plus a quantitative check or discriminating measurement. A personal rehearsal target is 18/24 with no zero on 1, 2, 5 or 6. Independently require two truthful professional examples. This is not a Neways scoring system.

# Radar engineering worked manual

## From a known RF signal to a verified measurement

**72 engineering topics · 9 workflow stages · 10 executable experiments**

Read each stage from the physical observation to the engineering decision. For a practical first pass, run [Lab 10](#lab10), then follow the links below to investigate an individual stage. Each topic includes the original field-reference explanation, a worked case, a design question and a verification action. The laboratory at the end of each stage applies selected concepts in Python.

**Running the examples.** Use Python 3 with NumPy installed. Copy one complete Python block into a notebook cell or script. Each block runs independently and includes a check. Reference outputs come from synthetic examples. Round-off and random results can vary across environments. Change one input at a time and update the assertion when changing the expected answer.

**Conventions.** Use metres, seconds, hertz and radians internally. Angles labelled ° use degrees. The symbol j is the imaginary unit. Range examples assume colocated transmitter and receiver in air with c ≈ 3×10⁸ m/s. Wavelength λ = c/f for carrier frequency f. Power ratios use 10 log₁₀ and equal-impedance amplitude ratios use 20 log₁₀. A dBm value is referenced to 1 mW. Test limits are illustrative engineering choices. Each worked case states its own local assumptions.

## Study routes

| Stage | Topics | Practical exercise |
|---|---|---|
| [1. Define the measurement](#stage1) | 01–07 | [Lab 1 · Audit a measurement claim](#lab1) |
| [2. Generate and inspect the RF signal](#stage2) | 08–20 | [Lab 2 · Build a power budget and plot range loss](#lab2) |
| [3. Condition and align the receiving channels](#stage3) | 21–27 | [Lab 3 · Calibrate a receiver on one record and test another](#lab3) |
| [4. Inspect the samples and separate frequency bands](#stage4) | 28–32 | [Lab 4 · Reorder a data cube and inspect its spectrum](#lab4) |
| [5. Estimate range and radial speed](#stage5) | 33–40 | [Lab 5 · Recover delay and compare it with an FMCW estimate](#lab5) |
| [6. Combine spatial measurements](#stage6) | 41–48 | [Lab 6 · Locate a reflector and diagnose a reversed array](#lab6) |
| [7. Detect, track and interpret the scene](#stage7) | 49–57 | [Lab 7 · Check CFAR statistically and follow one accepted measurement](#lab7) |
| [8. Integrate and sustain the processing chain](#stage8) | 58–64 | [Lab 8 · Measure memory and forecast a queue](#lab8) |
| [9. Verify and validate the reported measurement](#stage9) | 65–72 | [Lab 9 · Separate timing error from range bias](#lab9) |

## Workflow at a glance

```mermaid
flowchart TD
 A["1 Define the measurement"] --> B["2 Transmit and collect reflections"]
 B --> C["3 Condition and align receiver channels"]
 C --> D["4 Inspect samples and interference"]
 D --> E["5 Pulsed · match the echo"]
 D --> F["5 FMCW · analyse beat frequency"]
 E --> G["5 Estimate range and radial speed"]
 F --> G
 G --> H["6 Estimate direction with the array"]
 H --> I["7 Detect peaks and track objects"]
 H --> J["7 Accumulate weak returns along paths"]
 I --> K["7 Interpret the scene and report occupancy"]
 J --> K
 K --> L["9 Validate against independent measurements"]
 M["8 Integrate hardware and check processing limits"] -.-> C
 M -.-> K
```

**Reading the workflow.** This example follows a cart through an aisle. Choose the waveform branch used by the instrument. A conventional detector reports peaks before tracking, while track-before-detect retains weak evidence across frames. Both paths can support occupancy decisions. Section 8 applies across the chain. Some receivers dechirp before sampling, omit channelisation or form beams earlier.

**Two ways to use the guide.** For a bench test, inject a known signal and check what each channel records. For a field test, observe a moving reflector and compare the reported position with a separately measured trajectory. Injection downstream of the antennas cannot verify the antenna response.

<a id="stage1"></a>

## 1. Define the measurement

### 01 · Requirements

Statements of what the system must deliver under specified conditions.

**Everyday example** — “Measure the cart’s distance every tenth of a second while it crosses this aisle.”

**In the radar chain** — Before acquisition, specify the measured quantity, units, operating conditions, update rate and allowed error.

**Worked example** — A 2 m/s cart moves 0.20 m between reports at 10 Hz. To limit travel between reports to 0.10 m, require at least 2/0.10 = 20 Hz.

**Discussion · Does a 20 Hz average suffice?** A dropped report can double the gap. A higher rate also raises processing load.

**Verification** — Log successive acquisition times. Check the maximum gap against 50 ms, including during load spikes.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 02 · Acceptance criteria

Observable pass or fail rules tied to a requirement.

**Everyday example** — A scale passes if at least 95 of 100 readings fall within a marked band.

**In the radar chain** — Before testing, define a limit such as absolute range error ≤ 0.20 m on at least 95 of 100 scheduled observations. State how missing reports count.

**Worked example** — Of 100 scheduled observations, 94 meet tolerance, two exceed it and four are missing. Counting every scheduled observation gives 94%, below a 95% limit.

**Discussion · Why specify the denominator?** Counting only returns gives 94/96 = 97.9% and reverses the decision.

**Verification** — Remove a valid report deliberately. Confirm that availability falls and the omitted observation stays in the denominator.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 03 · Mathematical modelling of radar measurements

Representation of physical behaviour through quantities, equations and assumptions.

**Everyday example** — An echo takes twice the one-way travel time when you call and listen from the same spot.

**In the radar chain** — For a radar with transmitter and receiver together, predict round-trip delay τ = 2R/c. A reflector at 15 m gives about 100 ns in air.

**Worked example** — With wave speed c ≈ 3×10⁸ m/s, a 30 m outbound trip and a 30 m return take 60/c = 200 ns. A 3 ns timing bias adds 0.45 m to inferred range.

**Discussion · When does division by two fail?** Separate transmitter and receiver sites measure a sum of two different path lengths.

**Verification** — Draw both paths. At 30 m outbound and 18 m inbound the delay is 160 ns, which cannot identify either distance alone.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 04 · Scientific simulation

Execution of a model to generate predicted observations under controlled conditions.

**Everyday example** — Rehearse the same journey in a driving simulator with and without rain.

**In the radar chain** — Generate a delayed copy of a known signal, add noise and retain the injected delay as the answer key for processing tests.

**Worked example** — At 40 million samples/s each sample spans 25 ns. A 200 ns echo falls at lag 8. A 210 ns echo falls at lag 8.4.

**Discussion · Why simulate fractional delays?** Rounding to 8 samples hides a 10 ns error, equivalent to 1.5 m.

**Verification** — Generate a band-limited delayed waveform with a frequency-domain phase ramp and sufficient zero padding. Compare integer and fractional lags.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 05 · Scientific computing

Computational evaluation of scientific models and measured data with reproducible inputs and results.

**Everyday example** — Repeat a recipe with weighed ingredients and record each result.

**In the radar chain** — Run the same processing on simulated and recorded samples. Preserve sample rate, units, settings and input identifiers.

**Worked example** — Split 100 squared residuals into batches. The first 90 sum to 0.90 m² and the last 10 to 0.40 m². Overall RMS error is √(1.30/100) = 0.114 m.

**Discussion · Can batch RMS values be averaged?** Equal weighting gives 0.15 m because the smaller batch contributes disproportionately.

**Verification** — Compare a single pass with accumulated squared sums and counts. Use consistent missing-value rules.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 06 · Numerical methods

Algorithms for evaluating mathematical operations with finite samples and finite precision.

**Everyday example** — Estimate where the top of a hill lies between two survey markers.

**In the radar chain** — Fit a curve around a correlation maximum to estimate fractional delay. Test bias against simulated delays between samples.

**Worked example** — For peak samples L = 6, C = 10, R = 8, a parabolic fit gives offset (L−R)/[2(L−2C+R)] = +0.167 sample. At 10 ns/sample that adds 0.25 m.

**Discussion · When is interpolation unreliable?** Flat, clipped or overlapping peaks violate the assumed local shape.

**Verification** — Reject near-zero curvature and edge peaks. Reverse the three values and confirm the offset changes sign.

**Further reading** — [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)

### 07 · Test development

Design of controlled stimuli, observations and decision rules for checking system behaviour.

**Everyday example** — Check a ruler at several marked lengths and near both ends.

**In the radar chain** — Prepare zero-delay, known-delay and missing-signal cases. Specify expected outputs independently of the code being tested.

**Worked example** — Three delays × two amplitudes × two noise settings give 12 trials. Add one no-echo trial per noise setting for 14 cases.

**Discussion · Why include silence?** A peak finder always returns an index even when no object exists.

**Verification** — Require an explicit no-detection output. Repeat with independent noise to estimate variability.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)


<a id="lab1"></a>

### Lab 1 · Audit a measurement claim

A run has 100 scheduled observations. Keep absent reports visible. Compare an availability-aware rule with a returned-only rule. Both use a 0.20 m error limit.

```python
import numpy as np
e = np.r_[np.full(94, .08), .25, -.3, np.full(4, np.nan)]
good = np.isfinite(e) & (np.abs(e) <= .20)
rates = [good.mean(), good.sum()/np.isfinite(e).sum()]
print(np.round(rates, 4))
assert rates[0] < .95 <= rates[1]
```

**Reference run**

```text
[0.94   0.9792]
```

**Interpretation and next test** — Read the two rates in order. Separate availability from conditional accuracy in a report. Replace the four missing values with zero and explain the artificial improvement.

<a id="stage2"></a>

## 2. Generate and inspect the RF signal

### 08 · RF instrumentation

Equipment and measurement techniques for generating, observing and quantifying radio-frequency signals.

**Everyday example** — A tuning fork provides a known note and a tuner measures it.

**In the radar chain** — At the receiver input, establish the frequency and power at a named connector. Include cable and attenuator losses in the record.

**Worked example** — A −30 dBm source followed by 2 dB cable loss and 10 dB attenuation gives −42 dBm at the receiver connector.

**Discussion · Why name the reference plane?** A generator display excludes downstream cable losses.

**Verification** — Measure at the same connector and frequency. Compare the discrepancy with instrument uncertainty and check input limits before connection.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 09 · Signal generator

Instrument producing a controlled electrical waveform with specified frequency, level and modulation.

**Everyday example** — A musician plays the same reference note for each microphone.

**In the radar chain** — Feed each receiver channel the same test tone through a characterised splitter. Compare measured levels before introducing simulated echoes.

**Worked example** — An ideal equal two-way splitter halves the power, a 3.01 dB loss per output. With 0.5 dB excess loss, −20 dBm becomes −23.51 dBm per branch.

**Discussion · Can unequal readings prove a faulty receiver?** Branch losses may differ.

**Verification** — Swap splitter outputs. If the discrepancy follows a cable, characterise the distribution path first.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 10 · Spectrum analyser

Instrument displaying signal level as a function of frequency under specified measurement settings.

**Everyday example** — A music display shows a bass note and a faint high whistle separately.

**In the radar chain** — Inspect the source for unexpected tones before connecting the receiver. Record frequency span and resolution bandwidth so traces can be compared.

**Worked example** — For flat noise density −150 dBm/Hz and equivalent noise bandwidth 10 kHz, integrated noise is −150 + 10 log₁₀(10⁴) = −110 dBm.

**Discussion · What happens at 1 kHz?** The noise falls by 10 dB. Narrow settings typically take longer to settle.

**Verification** — Keep detector and averaging settings fixed. A resolved isolated tone should retain approximately the same integrated power.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)

### 11 · Hardware integration

Connecting physical components so their electrical, timing and data interfaces operate together.

**Everyday example** — A plug can fit while the connected devices expect different voltages.

**In the radar chain** — At the generator–receiver interface, check input ratings, impedance, cable routing and reference clock connections before applying the signal.

**Worked example** — Receiver A expects signed 16-bit samples. The bit pattern 0xFFFF represents −1 signed or 65,535 unsigned. One decoding choice creates a huge artificial impulse.

**Discussion · Why can a valid packet still be wrong?** Transport checks do not establish numerical meaning.

**Verification** — Send known words 0x0000, 0x0001, 0x7FFF and 0xFFFF. Verify sign, byte order and channel assignment.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 12 · Laboratory verification

Controlled measurement of a component or subsystem against defined requirements.

**Everyday example** — Check a stopwatch against a reference clock indoors before taking it to a race.

**In the radar chain** — Inject a known delay into the correlator test path. Compare the reported lag with the prediction and retain the raw data.

**Worked example** — A reference path predicts 80 ns. The measured delay is 83 ns with a ±5 ns tolerance. Residual +3 ns leaves 2 ns margin.

**Discussion · Is this a secure pass?** A measurement uncertainty interval of ±3 ns extends beyond the upper limit.

**Verification** — Record the decision rule. If the full interval must lie inside tolerance, investigate or retest.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 13 · Active pulsed radar / pulse radar

A system that transmits its own finite bursts and measures echoes relative to the transmit times.

**Everyday example** — Clap once in a tunnel and listen for the echo before clapping again.

**In the radar chain** — At transmission, record pulse start times. For colocated antennas, a 1 µs round trip corresponds to about 150 m after instrument delay correction.

**Worked example** — A 2 µs pulse occupies 600 m in space. If the receiver is unavailable during transmission plus 1 µs recovery, the earliest fully observable leading edge corresponds to c×3 µs/2 = 450 m.

**Discussion · Can a long pulse hide close objects?** Echoes may return during receiver blanking even when later processing compresses the pulse.

**Verification** — Sweep injected delay across the recovery boundary and measure partial-pulse loss.

**Further reading** — [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf)

### 14 · Linear frequency modulation (LFM) chirp

A waveform whose instantaneous frequency changes at a constant rate S = Δf/Δt during a sweep.

**Everyday example** — A whistle slides steadily from a low note to a high one.

**In the radar chain** — Use the sweep in a pulse or continuous transmission. A 100 MHz rise in 50 µs gives 2 MHz/µs. Inspect the measured sweep for deviations from a straight line.

**Worked example** — A sweep from 2 to 6 MHz in 20 µs has slope 0.2 MHz/µs. At 5 µs its frequency is 3 MHz. Integrated cycles over the sweep equal 4 MHz × 20 µs = 80.

**Discussion · Why integrate frequency for phase?** Multiplying instantaneous frequency by time would double the slope contribution.

**Verification** — Unwrap phase, difference adjacent samples and divide by 2π times the sampling interval. Compare at interval midpoints.

**Further reading** — [R9 · MathWorks · LFM pulse waveforms](https://www.mathworks.com/help/phased/ug/linear-frequency-modulated-pulse-waveforms.html)

### 15 · Frequency-modulated continuous-wave (FMCW) radar

Continuous transmission with varying frequency. Mixing a received sweep with a reference produces a beat signal that carries delay and Doppler information.

**Everyday example** — Compare a rising whistle with its echo. The delayed whistle is still on a lower note.

**In the radar chain** — For a stationary reflector on a linear ramp, beat frequency magnitude ≈ slope magnitude × delay. At 2 MHz/µs and 0.1 µs delay expect 200 kHz. Account for Doppler when the reflector moves.

**Worked example** — For slope S = 2×10¹² Hz/s and stationary beat 200 kHz, delay = 200,000/S = 100 ns, so range = 15 m. A 2 kHz additive Doppler term would bias that estimate by 0.15 m.

**Discussion · Why examine consecutive sweeps?** One beat alone can mix delay and motion.

**Verification** — Compare a fixed reflector and moving cart. Check the mixer sign convention before subtracting Doppler.

**Further reading** — [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf)

### 16 · Radar cross-section (RCS)

Equivalent scattering area σ in m² describing how strongly an object scatters energy towards the receiver for a particular frequency, aspect and polarisation.

**Everyday example** — A flat metal tray flashes brightly when tilted towards a lamp.

**In the radar chain** — In the scene model, rotate a reflector at fixed distance and observe the echo change. Use a characterised reference when checking absolute power.

**Worked example** — At fixed geometry a reference with σ = 2 m² returns −60 dBm. Another reflector gives −66 dBm. Estimated σ = 2×10^(−6/10) = 0.502 m².

**Discussion · Can this be used at every angle?** Scattering changes with orientation and polarisation.

**Verification** — Repeat at multiple aspects with the same range and gains. Check receiver linearity and background reflections.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 17 · Radar equation

For a free-space monostatic point target, received power Pᵣ = Pₜ Gₜ Gᵣ λ² σ / ((4π)³ R⁴ L). Pₜ is transmit power, G values are linear antenna gains, λ is wavelength, R is range and L ≥ 1 represents additional losses.

**Everyday example** — Light spreads on its way to a reflector and the reflected light spreads again on its way back.

**In the radar chain** — Predict power at the receiver input. Doubling range alone divides power by 16, a drop of about 12 dB. Compare like quantities such as peak powers.

**Worked example** — Take peak power 1 W, both linear gains 10, wavelength 0.03 m, σ = 1 m², range 10 m and additional loss factor 2. Numerator = 0.09. Denominator = (4π)³×10⁴×2. Result ≈ 2.27 nW or −56.44 dBm.

**Discussion · Why use linear gains?** Decibel gains represent logarithms. A 10 dBi gain is a factor of 10 and 20 dBi is 100.

**Verification** — Double range to 20 m. Expect about −68.49 dBm under the same point-scatterer far-field assumptions.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 18 · Link budget

An accounting of signal gains, losses and noise between specified measurement points, often expressed in decibels.

**Everyday example** — Track the balance after each deposit and withdrawal.

**In the radar chain** — Start with predicted echo power, account for cable loss once and compare with receiver noise over the relevant bandwidth. A −80 dBm signal and −95 dBm noise give 15 dB signal-to-noise ratio at that point.

**Worked example** — At about 290 K, thermal density ≈ −174 dBm/Hz. For 1 MHz and 5 dB noise figure the input-referred floor is −174 + 60 + 5 = −109 dBm. A −95 dBm echo gives 14 dB SNR.

**Discussion · What if the required SNR is 12 dB?** Only 2 dB margin remains before additional losses. Wider noise bandwidth reduces margin.

**Verification** — Terminate the input appropriately. Compare measured noise with the predicted floor referred to the same plane.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 19 · Clutter

Returns from scene features that compete with the objects of interest.

**Everyday example** — A shelf reflects the radar signal even when the aisle is empty.

**In the radar chain** — Before detection, compare empty and occupied recordings. Removing all stationary echoes can also remove a stationary person.

**Worked example** — Two successive complex samples contain shelf amplitude 8 and cart amplitudes +1 then −1. The readings are 9 and 7. Subtracting the second from the first leaves 2.

**Discussion · What is lost?** Any unchanged component cancels, including a stationary occupant. Independent noise variance doubles.

**Verification** — Repeat with the cart stopped. Check presence decisions before enabling background subtraction.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 20 · Multipath

Propagation via several routes between transmitter, object and receiver, producing delayed or phase-shifted copies.

**Everyday example** — A tiled wall adds an echo to a sound reaching you directly.

**In the radar chain** — During scene testing, change the position of a reflecting panel. Check whether a suspected extra object moves or fades while the real object remains fixed.

**Worked example** — A 30 m total direct path and 36 m reflected path differ by 6 m, or 20 ns. Interpreted as direct round trips, they appear at 15 and 18 m.

**Discussion · Will there always be two peaks?** Unresolved paths can add or cancel according to relative phase.

**Verification** — Move a reflective surface while keeping the cart fixed. Track changes in both peak position and amplitude.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)


<a id="lab2"></a>

### Lab 2 · Build a power budget and plot range loss

Use peak watts and linear gains. Compare a free-space prediction with four hypothetical bench measurements. The chart shows predicted path loss relative to the 10 m reading.

```python
import numpy as np
r = np.array([10., 20., 40., 80.])
p = 1*10*10*.03**2 / ((4*np.pi)**3*r**4*2)
dbm = 10*np.log10(p/1e-3)
measured = np.array([-56.5, -68.5, -80.6, -96.])
for d, level in zip(r, dbm):
    print(f"{d:3.0f} m {level:7.2f} dBm")
print("Residuals (dB)", np.round(measured-dbm, 2))
assert np.isclose(dbm[0], -56.44, atol=.01)
assert np.allclose(np.diff(dbm), -40*np.log10(2))
```

**Reference run**

```text
10 m  -56.44 dBm
 20 m  -68.49 dBm
 40 m  -80.53 dBm
 80 m  -92.57 dBm
Residuals (dB) [-0.06 -0.01 -0.07 -3.43]
```

```mermaid
xychart-beta
    title "Additional loss relative to 10 m"
    x-axis "Range (m)" [10, 20, 40, 80]
    y-axis "Loss (dB)" 0 --> 40
    bar [0, 12.04, 24.08, 36.12]
```

**Interpretation and next test** — Each doubling adds about 12 dB loss. The final observation is roughly 3.4 dB below prediction. Check the reference plane, scene and noise floor before changing the propagation model.

<a id="stage3"></a>

## 3. Condition and align the receiving channels

### 21 · Timing

The instants, intervals and time references associated with acquisition and processing events.

**Everyday example** — A photo has both an exposure time and a later file-save time.

**In the radar chain** — At capture, distinguish the sample timestamp from the packet arrival time. Use acquisition time for comparisons with a moving reference.

**Worked example** — A report captured at 1.000 s arrives at 1.080 s. At 2 m/s the cart travels 0.16 m during delivery.

**Discussion · Which time belongs to the observation?** Use acquisition time for measurement comparison and arrival time to assess latency.

**Verification** — Replay identical data with an added 50 ms transport delay. Measurement residuals should stay unchanged after timestamp alignment.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 22 · Synchronisation

Maintaining a defined relationship between clocks or events across devices.

**Everyday example** — Two cameras photograph a clap at the same instant and stay aligned throughout the recording.

**In the radar chain** — Check a common marker at the beginning and end of a capture. A changing offset suggests relative clock drift.

**Worked example** — A relative clock error of 2 parts per million accumulates 20 µs over 10 s. At 1 MHz this is 20 samples.

**Discussion · Can one offset correction fix it?** Relative frequency error produces a growing discrepancy.

**Verification** — Fit offset versus time using repeated markers. Check residuals after correcting both intercept and slope.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 23 · Delay

Time displacement between a signal and its corresponding observation.

**Everyday example** — Sound reaches the back row after the front row.

**In the radar chain** — At capture, measure the delay added by cables and electronics. Remove known instrument delay before converting propagation time to range.

**Worked example** — A 4 m cable with propagation speed 2×10⁸ m/s adds 20 ns on one traversal. If interpreted as radar flight time, this adds 3 m to range.

**Discussion · Should cable length be subtracted directly?** Cable velocity and number of traversals determine the correction.

**Verification** — Insert a second identical section and check for another 20 ns shift.

**Further reading** — [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)

### 24 · Phase

Position within a periodic cycle relative to a stated reference, measured in degrees or radians modulo one cycle.

**Everyday example** — Two swings move at the same rate but one reaches the top later.

**In the radar chain** — Compare simultaneous channel tones before beamforming. A 1 ns lag at 100 MHz corresponds to 36° of phase lag. One tone cannot reveal whole-cycle offsets.

**Worked example** — A 100 MHz tone has period 10 ns. A 12 ns lag gives 432° of lag, observed modulo 360° as 72°.

**Discussion · Can a single phase resolve delay?** A 2 ns lag produces the same observation.

**Verification** — Measure phase across frequency and unwrap it. For the convention exp(−j2πfτ), phase slope equals −2πτ.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 25 · Radar calibration

Establishing the relationship between instrument readings and known reference values, including uncertainty.

**Everyday example** — A scale consistently reads 20 g high on a known mass.

**In the radar chain** — Measure gain, phase and delay offsets using a common input. Save coefficients by channel and frequency, apply corrections and recheck with independent data.

**Worked example** — A reference of 1 at 0° appears as 0.8 at +20°. Multiply by the inverse response, 1.25 at −20°, to recover unit amplitude at 0°.

**Discussion · Why avoid large inverse gains?** A nearly dead channel would amplify noise and calibration errors.

**Verification** — Test another signal level and frequency. Record corrected gain and phase residuals by channel.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 26 · RF receiver architecture and limitations

Arrangement of filters, amplifiers, frequency conversion and sampling stages. Noise limits weak-signal visibility, while overload and finite bandwidth limit usable inputs.

**Everyday example** — A microphone may miss a whisper and distort a shout.

**In the radar chain** — Before digital processing, inject a weak tone, then add a stronger nearby tone. Check where gain compression or unwanted spectral lines first appear.

**Worked example** — A first amplifier has linear gain 10 and noise factor 2. A following stage has noise factor 4. Combined factor = 2 + (4−1)/10 = 2.3, or 3.62 dB.

**Discussion · Why place low-noise gain early?** It reduces downstream noise contribution but leaves less overload margin.

**Verification** — Measure weak-signal noise first, then add a strong neighbouring tone and check compression.

**Further reading** — [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html)

### 27 · Radar hardware impairments

Departures from ideal equipment behaviour such as oscillator phase noise, unequal channel gains and leakage from transmitter to receiver.

**Everyday example** — A camera lens adds flare beside a bright lamp.

**In the radar chain** — Record a clean reference tone and inspect its spectral skirt and mirror image. Repeat with a second source to distinguish source defects from receiver effects.

**Worked example** — A desired tone is −20 dBm and its mirror is −55 dBm. Image rejection = 35 dB. A correction that lowers the mirror to −65 dBm improves rejection by 10 dB.

**Discussion · Could the source create the mirror?** Yes. Receiver imbalance, generator spurs and spectral leakage can look similar.

**Verification** — Shift the tone relative to the receiver centre and repeat with a second source. Verify the desired tone is unchanged.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)


<a id="lab3"></a>

### Lab 3 · Calibrate a receiver on one record and test another

Assume a constant complex gain per channel, an identical reference at each input and no additive noise. Use a separate test phase so the test cannot pass by returning a constant.

```python
import numpy as np
gain = np.array([1., .8, 1.1])*np.exp(1j*np.deg2rad([0,20,-7]))
reference = np.ones(3, complex)
measured = reference*gain
correction = reference/measured
test = .5*np.exp(1j*np.deg2rad(40))
out = test*gain*correction
print("Magnitude", np.round(abs(out), 3))
print("Phase (deg)", np.round(np.angle(out, deg=True), 2))
assert np.allclose(out, test)
```

**Reference run**

```text
Magnitude [0.5 0.5 0.5]
Phase (deg) [40. 40. 40.]
```

**Interpretation and next test** — Every channel recovers the test amplitude and phase. A single tone cannot distinguish a fixed phase from a delay. Repeat at a second frequency before applying this correction over a wide band.

<a id="stage4"></a>

## 4. Inspect the samples and separate frequency bands

### 28 · Digital signal processing (DSP)

Mathematical operations on sampled signals to extract or modify information.

**Everyday example** — A recording app removes a steady hum and measures the pitch of a voice.

**In the radar chain** — After sampling, check sample order and scaling before filtering or transforming. Preserve an unprocessed capture for comparison.

**Worked example** — Average four independent samples with equal signal and noise standard deviation 2. The mean retains the signal and reduces noise standard deviation to 2/√4 = 1.

**Discussion · Why can averaging erase a return?** Phase rotation between complex samples causes cancellation.

**Verification** — Compare four identical unit samples with phases 0°, 90°, 180° and 270°. The latter average to zero.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 29 · Fast Fourier transform (FFT)

Efficient algorithm for calculating the discrete Fourier transform of a finite sequence.

**Everyday example** — A chord becomes a list of individual notes and their strengths.

**In the radar chain** — Across time samples, locate a test tone. At 1 MHz sampling with 1,000 samples and a 1,000-point FFT, bins are 1 kHz apart. Bin spacing alone does not guarantee two tones are separable.

**Worked example** — With sample rate 8 kHz and 16 samples, spacing is 500 Hz. A 1.5 kHz complex tone falls at index 3. Padding to 64 points moves it to index 12.

**Discussion · Does padding resolve closer tones?** It interpolates the spectrum without extending observation time.

**Verification** — Keep the record fixed and vary padding. Then lengthen the record and compare two nearby tones.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 30 · Channelisation

Splitting a wide frequency band into narrower filtered output streams, often at reduced sample rates.

**Everyday example** — One radio recording is separated into several stations that can be heard individually.

**In the radar chain** — Before per-band processing, sweep a tone across adjacent band edges. Check leakage, output rates and channel ordering.

**Worked example** — An eight-band critically sampled complex filter bank fed at 8 MHz yields eight 1 MHz output streams. A tone at 2.1 MHz lies 0.1 MHz above the 2 MHz channel centre in an unshifted uniform bank.

**Discussion · Why filter before reducing rate?** Other bands can alias into the selected stream. Sharper transitions require more computation.

**Verification** — Sweep through a boundary. Record adjacent-channel leakage and compensate filter delay when comparing phases.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)

### 31 · Radio-frequency interference (RFI) processing

Detection, characterisation or handling of unwanted radio signals entering the receiver.

**Everyday example** — A neighbour’s radio appears in a recording whenever it switches on.

**In the radar chain** — Inspect spectra over time. Mark the frequencies and intervals affected by a recurring external transmission and compare with a quiet recording.

**Worked example** — An interferer occupies 12 of 200 frames. The contaminated fraction is 6%. If it affects only one of eight equal bands, the affected time–band fraction is 12/1600 = 0.75%.

**Discussion · Why report both numbers?** Whole-frame rejection can sacrifice healthy bands.

**Verification** — Compare flagged bins with a controlled on/off record. Check that moving echoes are retained.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)

### 32 · Interference mitigation

Measures that reduce the effect of unwanted signals on the desired measurement.

**Everyday example** — Mute a brief burst of static and mark the gap in the recording.

**In the radar chain** — Before correlation, exclude contaminated samples or bands when appropriate. Track the discarded fraction and check whether the desired echo also weakened.

**Worked example** — Keeping 80 of 100 equal coherent observations gives 10 log₁₀(80/100) = −0.97 dB relative SNR under independent equal noise after perfect interference removal.

**Discussion · Is this the full cost?** Gaps change the spectral window and can raise sidelobes.

**Verification** — Apply the same mask to a clean tone. Compare peak level and largest off-peak response with the unmasked case.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)


<a id="lab4"></a>

### Lab 4 · Reorder a data cube and inspect its spectrum

Generate samples with axes [receiver, sweep, fast time]. Reorder to [fast time, receiver, sweep] and inject a known complex tone at bin 7. Use a rectangular observation with exactly seven cycles.

```python
import numpy as np
n = np.arange(64)
raw = np.ones((3, 8, 1))*np.exp(2j*np.pi*7*n/64)
cube = raw.transpose(2, 0, 1)
spec = np.fft.fft(cube, axis=0)/64
print("Shape", cube.shape, "Peak indices", np.unique(abs(spec).argmax(axis=0)))
print("Peak amplitude", round(abs(spec[7,0,0]), 3))
assert cube.shape == (64,3,8) and np.allclose(spec[7], 1)
```

**Reference run**

```text
Shape (64, 3, 8) Peak indices [7]
Peak amplitude 1.0
```

**Interpretation and next test** — All receivers and sweeps have the same frequency. Replace 7 with 7.4 only in the signal generator and observe leakage before reapplying a peak test. Adapted conceptually from R4 with new dimensions.

<a id="stage5"></a>

## 5. Estimate range and radial speed

### 33 · Correlation

Measure of similarity between signals as a function of relative shift. Complex cross-correlation conjugates one signal.

**Everyday example** — Slide two copies of a recording past each other until the same clap lines up.

**In the radar chain** — Compare the received samples with a known transmitted pattern. Locate the strongest relevant peak and verify the lag sign using a known delayed copy.

**Worked example** — For reference [1, −1, 1] and record [0, 0, 1, −1, 1], the fully overlapping dot products at lags 0, 1, 2 are 1, −2, 3. Best lag is +2.

**Discussion · What changes for complex samples?** Conjugate the reference so equal phase cancels in the product.

**Verification** — Swap the inputs of full correlation. Peak lag should change sign. Check magnitude if the echo phase is unknown.

**Further reading** — [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)

### 34 · Correlator

Hardware or software that computes correlation products, often accumulating them over time.

**Everyday example** — A device repeatedly slides two recordings and scores each alignment.

**In the radar chain** — In a delay estimator, compare echo and reference across lags. In an array, compare receiver pairs to measure relative coherence. The physical meaning depends on the inputs.

**Worked example** — Let channel A = [1, j] and B = jA, where j² = −1. The mean of B times conjugate(A) is j, giving +90° relative phase.

**Discussion · Why record the order?** Reversing the pair conjugates the product, changing the sign.

**Verification** — Inject the same signal into both paths. After calibration expect a real positive zero-lag product.

**Further reading** — [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)

### 35 · Matched filtering

Linear filtering with a time-reversed complex conjugate of the expected signal, maximising output signal-to-noise ratio at alignment for a known signal in white noise.

**Everyday example** — Slide a transparent pattern across a page until its markings coincide with the print.

**In the radar chain** — In pulsed range processing, correlate with the transmitted pulse. Check indexing with a zero-delay input before interpreting the peak location.

**Worked example** — For a length-4 template [1, 1, −1, 1] of unit samples, exact alignment gives peak 4. With independent unit-variance noise the output noise variance is 4. Power SNR = 16/4 = 4, or 6.02 dB.

**Discussion · Why can a longer template fail?** Timing, Doppler or waveform mismatch reduces coherent addition.

**Verification** — In full convolution subtract template length minus one from the peak index. Compare with direct correlation.

**Further reading** — [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html)

### 36 · Pulse compression

Processing a long coded or swept pulse to produce a narrow response in delay while retaining the benefit of transmitted energy.

**Everyday example** — A long musical phrase gives one sharp recognition cue when the whole phrase lines up.

**In the radar chain** — After matched filtering an LFM pulse, measure the compressed peak width and nearby sidelobes. For effective bandwidth B the characteristic width is about 1/B.

**Worked example** — A 20 µs pulse spanning 10 MHz has time–bandwidth product 200. Its nominal compressed width is 1/B = 100 ns, corresponding to approximately 15 m in range.

**Discussion · Why taper a matched filter?** Lower sidelobes can expose a faint neighbour at the cost of a wider main lobe and some SNR.

**Verification** — Use one strong echo, then add a weak delayed copy. Compare measured peak width and sidelobes under identical normalisation.

**Further reading** — [R9 · MathWorks · LFM pulse waveforms](https://www.mathworks.com/help/phased/ug/linear-frequency-modulated-pulse-waveforms.html)

### 37 · Range resolution

Smallest range separation at which two comparable objects can be distinguished under a defined criterion. An ideal monostatic estimate is c/(2B), with c the wave speed.

**Everyday example** — Two adjacent fence posts merge into one blur at a distance.

**In the radar chain** — For 100 MHz effective bandwidth expect roughly 1.5 m. Test two reflectors at varying separations. Estimating one peak precisely is a different measurement.

**Worked example** — To separate equal reflectors about 0.75 m apart under the ideal criterion, solve B = c/(2ΔR) = 200 MHz. At 100 MHz the nominal separation is 1.5 m.

**Discussion · Why can a 1 cm display increment mislead?** Display precision does not determine the width of the physical response.

**Verification** — Sweep reflector spacing around 0.75 m and state the valley-depth criterion used to count two peaks.

**Further reading** — [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf)

### 38 · Range–Doppler processing

Joint estimation of distance and radial motion from samples within each pulse or sweep and phase evolution across coherent repetitions.

**Everyday example** — Two people stand equally far away. One walks towards you while the other stays still.

**In the radar chain** — Form a range profile per repetition, then transform each range cell across repetitions. Check the velocity sign with a cart moving in a known direction.

**Worked example** — A data block has 256 fast samples and 64 sweeps spaced 100 µs apart. Slow-time sampling is 10 kHz. Doppler spacing = 10,000/64 = 156.25 Hz. Bin +4 means +625 Hz or +1.5625 m/s at λ = 5 mm.

**Discussion · What if the axes are swapped?** A valid-looking transform can have incorrect physical units.

**Verification** — Inject one known tone on each axis. Confirm that reversing only slow-time phase reverses velocity while range stays fixed.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 39 · Velocity resolution

Smallest distinguishable radial-speed difference. For coherent, monostatic, narrowband measurements the approximate scale is λ/(2T), where T is coherent observation time.

**Everyday example** — Listen longer to distinguish two nearly identical musical notes.

**In the radar chain** — At 5 mm wavelength and 50 ms observation time the nominal separation is 0.05 m/s. Check whether tapering or acceleration broadens the peaks.

**Worked example** — At λ = 5 mm and observation time 25 ms, nominal speed resolution = 0.005/(2×0.025) = 0.10 m/s. Doubling observation time halves that spacing.

**Discussion · Why limit observation time?** Acceleration and movement across range cells can smear energy, and long records increase latency.

**Verification** — Compare constant-speed and accelerating simulations at both durations. Measure peak width as well as bin spacing.

**Further reading** — [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf)

### 40 · Range and Doppler ambiguity

Different distances or speeds can give indistinguishable sampled observations. A waveform’s ambiguity function also describes matched-filter response versus delay and Doppler offset.

**Everyday example** — A clock reading of three o’clock alone cannot tell you which day it is.

**In the radar chain** — For identical pulses 100 µs apart, delays differing by one interval correspond to ranges 15 km apart. Inspect a simulated delay–Doppler response for competing peaks and distinguish repetition effects from waveform sidelobes.

**Worked example** — With 1 ms between identical observations, Doppler sampling is 1 kHz. A +600 Hz tone appears at −400 Hz. At λ = 5 mm a true +1.5 m/s then appears as −1 m/s.

**Discussion · Why can the sign change?** Phase increments differing by one full turn are indistinguishable.

**Verification** — Sample both tones at 1 ms intervals and compare complex values. Repeat at 0.8 ms to see the ambiguity change.

**Further reading** — [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf)


<a id="lab5"></a>

### Lab 5 · Recover delay and compare it with an FMCW estimate

Use independent synthetic pulsed and continuous-wave records for the same 15 m stationary reflector. The pulsed example uses a complex chirp, 100 MHz sampling and a 10-sample delay. The FMCW input is already dechirped.

```python
import numpy as np
c = 3e8
fs = 100e6
t = np.arange(200)/fs
tx = np.exp(1j*np.pi*10e12*t**2)
rx = np.pad(tx, (10, 25))
y = np.convolve(rx, tx[::-1].conj())
lag = abs(y).argmax() - len(tx) + 1
S, fb_fs = 2e12, 1e6
beat = np.exp(2j*np.pi*200e3*np.arange(50)/fb_fs)
f = np.fft.fftfreq(50, 1/fb_fs)[abs(np.fft.fft(beat)).argmax()]
ranges = [lag*c/(2*fs), f*c/(2*S)]
print("Lag and beat (Hz)", lag, round(f))
print("Ranges (m)", np.round(ranges, 3))
assert np.allclose(ranges, 15)
```

**Reference run**

```text
Lag and beat (Hz) 10 200000
Ranges (m) [15. 15.]
```

**Interpretation and next test** — Both outputs agree by construction. The pulse sweep spans about 20 MHz and the FMCW observation spans 100 MHz. Equal single-object estimates do not imply equal ability to separate two objects.

<a id="stage6"></a>

## 6. Combine spatial measurements

### 41 · Antenna array / array system

Multiple antenna elements at known locations with associated signal paths used jointly.

**Everyday example** — Two ears hear the same sound from slightly different positions.

**In the radar chain** — At reception, map physical element coordinates to recorded channel numbers. Reversing the channel order can reverse the inferred direction.

**Worked example** — Eight elements with 2.5 mm spacing span seven gaps, or 17.5 mm. A swapped connector changes the channel order while leaving the mechanical span unchanged.

**Discussion · Why measure element centres?** The phase model depends on actual sensor positions.

**Verification** — Record phase for a known off-axis source. A local reversal can reveal swapped channels that a broadside test misses.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 42 · Array processing / antenna array processing

Joint processing of signals from spatially separated sensors using their geometry and relative signal relationships.

**Everyday example** — Find a caller by comparing when the voice reaches several microphones.

**In the radar chain** — Across calibrated receivers, compare phase or delay with the expected pattern for a known direction. Inspect individual channels before combining them.

**Worked example** — For two elements separated by half a wavelength, adjacent phase is π sin θ radians in the chosen convention. At 30° from broadside the increment is π/2.

**Discussion · Why can larger spacing be risky?** Multiple directions may produce equivalent wrapped phase differences.

**Verification** — Generate the expected phase sequence for 0° and ±30°. Confirm sign and ordering before processing field data.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 43 · Beamforming

Combining element signals with selected delays or complex weights to produce a directional response.

**Everyday example** — Shift several recordings so one speaker’s words line up, then add them.

**In the radar chain** — Align channels for a trial direction and sum them. Sweep the assumed direction and check that the strongest response to an isolated reflector is near its surveyed bearing.

**Worked example** — Four aligned unit signals sum to 4. Independent unit noise variances sum to 4. Output SNR is 16/4 = 4, a 6.02 dB gain over one channel.

**Discussion · Does dividing the sum by four lose SNR?** It scales signal and noise together. Correlated noise can reduce the gain.

**Verification** — Compare measured output variance for independent noise and for identical noise across channels.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 44 · Multiple-input multiple-output (MIMO) radar

Several transmit and receive paths provide separable transmitter–receiver observations that can form a virtual array.

**Everyday example** — Several people take turns calling while several listeners record each echo.

**In the radar chain** — After separating transmitters, map each pair to its virtual position. Two transmitters and four receivers give eight pairs, possibly fewer distinct positions. Check motion between transmissions.

**Worked example** — In half-wavelength units place transmitters at [0, 4] and receivers at [0, 1, 2, 3]. Pairwise sums cover 0 through 7. Moving the second transmitter to 2 leaves only six distinct locations.

**Discussion · Why do positions add?** Under a far-field model the transmit and receive propagation phases add.

**Verification** — Enumerate sums and count unique locations. Check inter-transmission phase for a moving reflector before combining time-separated paths.

**Further reading** — [R11 · MathWorks · Virtual arrays](https://www.mathworks.com/help/radar/ug/increasing-angular-resolution-virtual-arrays-mimo.html)

### 45 · Massive MIMO

Large-scale multi-antenna operation with many controllable paths. The term has no universal element-count threshold and is also used in communications.

**Everyday example** — A large choir requires more coordination than a quartet.

**In the radar chain** — When scaling a radar array, measure calibration time and data volume as channels increase. Count independent spatial observations separately from physical channels.

**Worked example** — A 64-channel spatial covariance matrix contains 4,096 complex entries. At 8 bytes each this is 32 KiB. Doubling channels makes it 128 KiB.

**Discussion · Why can a larger array yield unstable estimates?** With 32 snapshots the uncentred sample covariance has rank at most 32.

**Verification** — Measure numerical rank and condition number before inversion. Compare results with more snapshots.

**Further reading** — [R11 · MathWorks · Virtual arrays](https://www.mathworks.com/help/radar/ug/increasing-angular-resolution-virtual-arrays-mimo.html)

### 46 · Direction of arrival (DoA)

Direction from which a wave reaches an array, relative to defined axes, commonly expressed as azimuth and elevation.

**Everyday example** — Your ears use small arrival differences to locate a ringing phone.

**In the radar chain** — Estimate the bearing from channel phase or delay differences. Test with a known reflector on each side of the array to check sign and orientation.

**Worked example** — For half-wavelength spacing and adjacent phase +π/3, sin θ = 1/3 and θ ≈ 19.47° from broadside.

**Discussion · What if an uncorrected +10° phase offset remains?** The inferred angle becomes arcsin(70/180) ≈ 22.89°.

**Verification** — Compare equal positive and negative test bearings. A shared phase offset can bias both.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 47 · Angular resolution

Minimum angular separation at which two comparable sources can be distinguished. Near broadside, λ/D radians gives a conventional scale for aperture length D.

**Everyday example** — Two distant headlights appear as a single light until you get closer.

**In the radar chain** — For λ = 5 mm and D = 0.10 m, the scale is 0.05 rad or 2.9°. Sweep the separation of two simulated sources and check the actual response.

**Worked example** — With aperture 0.10 m and wavelength 0.005 m, characteristic width is 0.05 rad. At 20 m the small-angle cross-range scale is about 1 m.

**Discussion · Why is this approximate?** Aperture taper, look direction, estimator and separation criterion affect the result.

**Verification** — Test two equal sources around broadside, then repeat off-axis. Record the minimum separable angle under the same criterion.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)

### 48 · Antenna nulling

Selecting array weights to reduce sensitivity in a specified direction through destructive combination.

**Everyday example** — Two matching ripples cancel where a crest meets a trough.

**In the radar chain** — During beamforming, compare the response towards an interfering source and a wanted reflector before and after weighting. Check for loss when both are close in angle.

**Worked example** — A two-channel difference (x₁−x₂)/2 cancels a common unit signal. A 2% amplitude mismatch leaves magnitude 0.01, or −40 dB relative to unit amplitude.

**Discussion · What desired signal is lost?** A wanted signal with the same channel response is cancelled too.

**Verification** — Measure rejection and desired-direction gain together. Repeat after changing frequency and calibration.

**Further reading** — [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html)


<a id="lab6"></a>

### Lab 6 · Locate a reflector and diagnose a reversed array

Model a narrowband plane wave on eight half-wavelength-spaced elements. Scan a conventional beam by taking the conjugate inner product with each candidate direction.

```python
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
```

**Reference run**

```text
Forward and reversed (deg) [30, -30]
```

**Interpretation and next test** — Reversing the channel map mirrors the bearing. Repeat at 0° to see why a single broadside calibration can miss this error. The grid step sets reporting granularity.

<a id="stage7"></a>

## 7. Detect, track and interpret the scene

### 49 · Detection theory

Statistical methods for deciding whether observations support a signal being present against a background-only hypothesis.

**Everyday example** — A doorbell microphone must distinguish a real ring from street noise.

**In the radar chain** — At the detector, sweep a threshold over labelled empty and occupied recordings. Report the fractions of actual targets detected and background trials falsely declared positive.

**Worked example** — Of 200 target-present trials, 180 are detected. Of 1,000 empty trials, 10 trigger. Estimated detection probability = 0.90 and false-alarm probability = 0.01.

**Discussion · Is 1% the fraction of reports that are wrong?** Here that fraction is 10/(180+10) = 5.26%, which also depends on prevalence.

**Verification** — Sweep the threshold using the same labelled trials. Report whether a trial is a cell, frame or event.

**Further reading** — [R3 · MathWorks — CFAR detectors](https://www.mathworks.com/help/phased/ug/constant-false-alarm-rate-cfar-detectors.html)

### 50 · Constant false alarm rate (CFAR)

Adaptive detection that estimates a local background and scales it to target a chosen false-alarm probability under stated assumptions.

**Everyday example** — A whisper stands out in a library but disappears in a café.

**In the radar chain** — On a power map, leave guard cells around the test cell and estimate background from surrounding training cells. Verify false alarms on empty scenes and check clutter boundaries separately.

**Worked example** — For 16 independent exponential training powers and intended false-alarm probability 0.001, scale α = 16(0.001^(−1/16)−1) ≈ 8.64. A training mean of 2 sets threshold 17.28. A test power of 18 passes.

**Discussion · Why exclude neighbours?** Signal leakage biases the training mean upward. Correlated or nonuniform backgrounds can invalidate the nominal rate.

**Verification** — Run the noise experiment in Lab 7. Repeat with one bright training cell and measure how often a fixed target passes.

**Further reading** — [R3 · MathWorks — CFAR detectors](https://www.mathworks.com/help/phased/ug/constant-false-alarm-rate-cfar-detectors.html)

### 51 · Track-before-detect

Accumulation of evidence along plausible trajectories before making a final detection decision on weak returns.

**Everyday example** — A faint dot becomes convincing when it moves consistently across several photographs.

**In the radar chain** — Branch from successive intensity maps before discarding weak cells. Compare accumulated evidence for candidate paths against empty-scene trials to quantify false tracks.

**Worked example** — Three weak cells along a candidate path have powers 4, 5 and 4. None exceeds a single-frame limit of 6. Their sum 13 exceeds an illustrative path threshold of 12.

**Discussion · Can the same threshold be used after searching thousands of paths?** The best noise path grows as more alternatives are searched.

**Verification** — Calibrate the maximum path score on empty sequences with the same search size. Compare against conventional detection at equal false-track rate.

**Further reading** — [R3 · MathWorks — CFAR detectors](https://www.mathworks.com/help/phased/ug/constant-false-alarm-rate-cfar-detectors.html)

### 52 · Target tracking

Association of measurements over time to maintain estimates of object identity and motion.

**Everyday example** — Follow one shopping trolley through a crowd even when it briefly disappears.

**In the radar chain** — After detection, predict the next position, associate nearby observations and record missed updates. Check identity swaps when two paths cross.

**Worked example** — A cart at 10 m moving at 2 m/s is predicted at 10.4 m after 0.2 s. Reports at 10.5 and 11.1 m have residuals 0.1 and 0.7 m. A ±0.3 m gate admits only the first.

**Discussion · Does the nearest point always belong to the cart?** Crossings can cause identity swaps. A narrow gate can lose manoeuvring objects.

**Verification** — Replay two crossing trajectories and count identity changes as well as position errors.

**Further reading** — [R12 · MathWorks · Linear Kalman filters](https://www.mathworks.com/help/fusion/ug/linear-kalman-filters.html)

### 53 · Kalman filtering

Recursive estimation of state and uncertainty using a linear prediction model and a measurement update. Under Gaussian assumptions it gives the conditional mean for the linear model.

**Everyday example** — Combine your estimate of how far a train travelled with a noisy location reading.

**In the radar chain** — Predict position and speed between radar frames. Weight a new position by its uncertainty relative to the prediction. Inspect measured-minus-predicted residuals for bias.

**Worked example** — A scalar prediction of 10 m with variance 4 m² meets a reading of 11 m with variance 1 m². Gain K = 4/(4+1) = 0.8. Updated mean = 10.8 m and variance = (1−K)4 = 0.8 m².

**Discussion · What if the reading is noisier?** Increasing its variance to 16 m² lowers K to 0.2 and gives 10.2 m.

**Verification** — Check that posterior variance stays nonnegative. Plot residuals over time. Sustained bias suggests model or alignment error.

**Further reading** — [R12 · MathWorks · Linear Kalman filters](https://www.mathworks.com/help/fusion/ug/linear-kalman-filters.html)

### 54 · Sensor fusion

Combining observations or estimates from multiple sensors while accounting for timing, geometry and uncertainty.

**Everyday example** — Use both sight and hearing to locate a cyclist.

**In the radar chain** — Align radar and camera observations in time and coordinates before association. Reserve independent data for validation to avoid testing a fused result against itself.

**Worked example** — Independent unbiased estimates 10 m and 11 m have variances 1 and 4 m². Inverse-variance weighting gives (10+11/4)/(1+1/4) = 10.2 m and variance 0.8 m².

**Discussion · Why can fusion be overconfident?** A shared timing or calibration error violates independence.

**Verification** — Compare fused residuals with an independent reference. Repeat with the same artificial offset on both sensors.

**Further reading** — [R12 · MathWorks · Linear Kalman filters](https://www.mathworks.com/help/fusion/ug/linear-kalman-filters.html)

### 55 · Radar perception

Interpreting radar observations as meaningful objects, movements or scene properties.

**Everyday example** — A person sees separate moving points and recognises a cart crossing an aisle.

**In the radar chain** — Group related returns into an object and estimate its extent and motion. Check whether a long cart is split into several objects.

**Worked example** — Points along an aisle occur at 2.0, 2.1, 2.3 and 4.0 m. Adjacent gaps are 0.1, 0.2 and 1.7 m. Linking gaps ≤0.3 m yields two groups centred at 2.13 and 4.0 m.

**Discussion · What if two carts touch?** A distance-only rule may merge them. Velocity differences can provide extra evidence.

**Verification** — Change the gap limit to 0.15 m. The count becomes three. Compare against hand-labelled scenes before selecting a rule.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 56 · AI-driven radar perception

Use of trained models to infer scene properties from radar samples, maps, point sets or tracks.

**Everyday example** — Learn to distinguish carts from walkers by studying labelled examples.

**In the radar chain** — Train on labelled maps, then evaluate on different rooms and recording sessions. Compare with a simple rule using the same test scenes.

**Worked example** — A classifier reports 36 true occupied, 4 missed occupied, 6 false occupied and 54 true empty frames. Precision = 36/42 = 85.7%. Recall = 36/40 = 90%.

**Discussion · Why split by room or session?** Neighbouring frames share background and motion, so random frame splitting can inflate results.

**Verification** — Hold out complete sessions. Compare the model with a simple threshold on identical records and report performance per room.

**Further reading** — [R13 · scikit-learn · Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)

### 57 · Radar occupancy detection

Determining whether a defined region contains an object or person of interest during a stated interval.

**Everyday example** — A meeting room remains occupied while everyone sits quietly.

**In the radar chain** — At the application output, test arrival, prolonged stillness and departure. Measure false vacancies and the time taken to clear an empty room.

**Worked example** — At 10 reports/s a policy requires five consecutive empty readings. If the last occupied report is at 0 s, the empty readings at 0.1 through 0.5 s release the room at 0.5 s.

**Discussion · Why wait?** Persistence suppresses isolated misses at the cost of delayed release. Missing messages need their own state.

**Verification** — Insert one occupied reading at 0.3 s. Confirm the empty count resets. Test motionless occupants separately.

**Further reading** — [R3 · MathWorks — CFAR detectors](https://www.mathworks.com/help/phased/ug/constant-false-alarm-rate-cfar-detectors.html)


<a id="lab7"></a>

### Lab 7 · Check CFAR statistically and follow one accepted measurement

Draw independent exponential powers with mean one. Each row represents an independent trial with 16 training cells and a separate test cell. No guard cells are needed in this synthetic experiment because there is no leakage.

```python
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
```

**Reference run**

```text
Scale, false alarms, expected SD 8.639 100 9.99
Target pass fractions 0.93 0.0
Updated position (m) 10.8
```

**Interpretation and next test** — The expected count is 100 with standard deviation about 10. The five-standard-deviation check catches gross errors. Adding 30 power units to one reference cell raises the threshold. The final line is a separate scalar update for an already associated return. Real maps require guard cells and empirical testing. See R3 and R12.

<a id="stage8"></a>

## 8. Integrate and sustain the processing chain

### 58 · System integration

Combining hardware, software and interfaces into an operational measurement chain.

**Everyday example** — A camera and map app both work but disagree on whether angles use degrees or radians.

**In the radar chain** — Follow one frame from input to output. Check timestamps, channel order, units and coordinate conventions at each handoff.

**Worked example** — A sensor reports bearing 30° at 10 m. With forward x and left y, x = 10 cos 30° = 8.66 m and y = 10 sin 30° = 5 m.

**Discussion · Why can range checks miss a frame error?** Reversing y preserves distance while mirroring the scene.

**Verification** — Send test bearings 0°, +90° and −90° through every interface. Check radians, degrees and axis direction.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 59 · Performance engineering

Measurement and improvement of resource use and execution time against operating requirements.

**Everyday example** — A checkout must keep up with customers even during a rush.

**In the radar chain** — During continuous capture, record processing time, queue depth and dropped frames. Repeat with peak input load.

**Worked example** — At 50 frames/s the time budget is 20 ms/frame. A single worker using 22 ms/frame accumulates 2 ms of lag per frame or 0.20 s over 100 frames.

**Discussion · Can buffering fix sustained overload?** It delays the first drop while queue latency grows.

**Verification** — Measure queue length and high-percentile latency over a long replay. Include startup and burst traffic.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 60 · Data throughput

Amount of data transferred or processed per unit time.

**Everyday example** — A conveyor carries a certain number of boxes each second.

**In the radar chain** — At the acquisition link, four channels × 1 million samples/s × 4 bytes per sample give 16 MB/s of payload. Allow separately for transport overhead.

**Worked example** — Eight receivers × 2 million complex samples/s × 4 bytes per sample = 64 MB/s. With 10% overhead relative to payload the link must carry 70.4 MB/s or 563.2 Mbit/s.

**Discussion · What does 4 bytes mean?** Two 16-bit components. Converting to complex64 doubles the internal rate.

**Verification** — Count actual payload bytes and sequence gaps over ten seconds. Expect 640 MB excluding overhead.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 61 · Memory consumption

Storage occupied by live data, temporary arrays, buffers and processing state.

**Everyday example** — A workbench needs room for both parts and tools.

**In the radar chain** — At 16 MB/s, a two-second raw buffer holds 32 MB in decimal units. Measure peak usage while transforms and copies coexist.

**Worked example** — A frame of 8 channels × 128 sweeps × 256 samples in complex64 occupies 2,097,152 bytes or 2 MiB. Three such buffers require 6 MiB.

**Discussion · Why might measured use be higher?** Transforms, upcasting and non-contiguous copies can create temporary arrays.

**Verification** — Inspect dtype and array byte counts at each step. Measure peak resident memory during sustained replay.

**Further reading** — [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html)

### 62 · Computational efficiency

Useful processing completed per unit of work, time or other computing resource under stated conditions.

**Everyday example** — Preparing several meals together shares the effort of heating the oven.

**In the radar chain** — Compare batched and individual FFTs on identical frames. Check numerical agreement, processing time and peak memory before choosing.

**Worked example** — A 10 ms frame spends 6 ms in transforms and 4 ms elsewhere. A threefold transform speedup gives 6/3 + 4 = 6 ms, an overall improvement of 1.67×.

**Discussion · Why does speedup saturate?** Unchanged work sets a 4 ms lower bound in this model.

**Verification** — Benchmark the full chain after warm-up. Check numerical tolerances and include transfers.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)

### 63 · FPGA, CPU and GPU processing allocation

Partitioning work among field-programmable gate arrays for configurable hardware pipelines, central processing units for general logic and graphics processing units for parallel computation.

**Everyday example** — A conveyor handles repetitive steps, a team works on batches and a coordinator handles exceptions.

**In the radar chain** — Trial streaming filters on an FPGA, batches of transforms on a GPU and track management on a CPU. Include transfers and queueing when comparing end-to-end delay.

**Worked example** — Assume sequential FPGA filtering 2 ms, transfer 3 ms, GPU transforms 4 ms and CPU reporting 2 ms. Latency = 11 ms. A 10 ms deadline is missed by 1 ms.

**Discussion · Can pipelining help?** Overlap can improve throughput across frames while one frame still takes 11 ms.

**Verification** — Timestamp boundaries on a common timebase. Compare an integrated implementation with fewer transfers under the same load.

**Further reading** — [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html)

### 64 · Manufacturability

Ability to build and calibrate units consistently within specified tolerances, time and cost.

**Everyday example** — A recipe must work across many kitchens with slightly different ovens.

**In the radar chain** — During design, provide accessible test points and repeatable fixtures. Compare channel variation and calibration duration across a pilot batch.

**Worked example** — Of 50 units, 45 pass on first test and four more pass after recalibration. First-pass yield is 90% and eventual yield is 98%.

**Discussion · Which number estimates rework?** The initial five failures drive retest load even if most recover.

**Verification** — Break down failures by fixture, batch and temperature. Retest a known-good unit before changing calibration limits.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)


<a id="lab8"></a>

### Lab 8 · Measure memory and forecast a queue

Allocate one frame with the declared dimensions. Simulate 100 sequential frames arriving every 20 ms while service takes 22 ms. A queue starts empty.

```python
import numpy as np
frame = np.empty((8,128,256), dtype=np.complex64)
finish = 0
for arrival in range(0,2000,20):
    finish = max(finish, arrival) + 22
print("MiB per frame", frame.nbytes/2**20)
print("Backlog at 2 s (ms)", finish-2000)
print("Last latency (ms)", finish-arrival)
assert frame.nbytes == 2**21 and finish == 2200
```

**Reference run**

```text
MiB per frame 2.0
Backlog at 2 s (ms) 200
Last latency (ms) 220
```

**Interpretation and next test** — Backlog at the end of the arrival period and latency of the last frame are different quantities. Buffering accommodates short bursts. A sustained deficit requires faster service, parallelism or reduced input.

<a id="stage9"></a>

## 9. Verify and validate the reported measurement

### 65 · Verification

Objective evidence that specified requirements have been met.

**Everyday example** — Check whether a ruler’s marks match a certified length.

**In the radar chain** — At subsystem and system outputs, compare observed results with the written acceptance criteria. Record configuration and failures.

**Worked example** — Five requirements each have a test. Three pass, one fails and one is unexecuted. Mapping coverage is 100%, execution coverage 80% and demonstrated compliance 60%.

**Discussion · Can coverage alone support release?** A linked test can be missing evidence or failing.

**Verification** — Trace each requirement to a dated result, configuration and outstanding deviation. Recheck after changes.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 66 · Sensor verification

Checking sensor outputs against known inputs or independently measured physical quantities.

**Everyday example** — Drive past surveyed markers and check the reported position at each one.

**In the radar chain** — Compare radar range with the distance from the radar origin to a surveyed reflector. Repeat across the working field of view.

**Worked example** — Known ranges [5, 10, 15] m produce [5.1, 10.1, 15.1] m. Average residual = +0.10 m. Subtracting that bias fits all three points.

**Discussion · Does this prove accuracy?** The same three points were used for calibration.

**Verification** — Check an independent 12 m point at another temperature. A corrected result of 12.06 m leaves +0.06 m residual.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 67 · Global Positioning System (GPS)

Satellite navigation system providing position, velocity and timing estimates.

**Everyday example** — A receiver on a cart records where it travelled.

**In the radar chain** — In the independent reference path, convert antenna positions into the radar coordinate frame. Account for the distance between the antenna and reflector.

**Worked example** — In a local horizontal frame, antenna coordinates are (3, 4) m. A known reflector offset of (+0.3, +0.4) m in that frame moves the reflector to (3.3, 4.4) m. Range changes from 5 to 5.5 m.

**Discussion · What changes on turns?** A body-fixed offset rotates with the cart and must be transformed before addition.

**Verification** — Repeat with the cart reversed. Include vertical separation when comparing slant range.

**Further reading** — [R14 · ESA Navipedia · RTK fundamentals](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

### 68 · Real-time kinematic positioning (RTK)

Satellite positioning technique using carrier-phase measurements and reference corrections to obtain precise relative positions.

**Everyday example** — Two surveyors share observations so they can measure their separation more precisely.

**In the radar chain** — For outdoor comparison, log solution status and uncertainty with each position. Flag periods when the carrier-phase ambiguities are unresolved.

**Worked example** — Out of 600 positioning epochs, 540 are fixed solutions, 40 float and 20 missing. Fixed availability is 90%. An error score on fixed epochs alone omits 10% of the route.

**Discussion · Does fixed status guarantee truth?** Multipath, wrong ambiguity resolution or datum errors can still bias the result.

**Verification** — Check known survey marks before and after the route. Report excluded sections and correction age.

**Further reading** — [R6 · ESA Navipedia — RTK standards](https://gssc.esa.int/navipedia/index.php/RTK_Standards)

### 69 · Optical reference comparison

Comparison with measurements from an independently characterised optical system.

**Everyday example** — A calibrated overhead camera watches the cart pass floor marks.

**In the radar chain** — Map optical and radar observations to a common frame and time. Correct for any separation between the optical marker and radar reflector.

**Worked example** — On a calibrated plane a 2 m marker spans 400 pixels. Locally the scale is 5 mm/pixel. A 6-pixel displacement corresponds to 30 mm.

**Discussion · Will this scale hold across an oblique image?** Perspective makes the conversion position-dependent.

**Verification** — Validate the image-to-ground mapping at withheld points near corners and centre. Check capture time separately.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 70 · Measurement validation

Assessment of whether measured values are credible and sufficiently accurate for their intended use, considering uncertainty.

**Everyday example** — A kitchen scale may work for flour while being too coarse for a tiny spice portion.

**In the radar chain** — Check observed errors against reference uncertainty, alignment uncertainty and the application tolerance. Report inconclusive results when the reference cannot discriminate the required error.

**Worked example** — Independent standard uncertainties of 0.03 m for position and 0.04 m for timing expressed as displacement combine to √(0.03²+0.04²) = 0.05 m. With coverage factor 2 the interval is ±0.10 m.

**Discussion · How does this affect a 0.20 m limit?** A residual of 0.15 m has an upper bound of 0.25 m. A full-containment rule cannot confirm a pass.

**Verification** — State the coverage factor and decision rule. Include covariance if uncertainty sources share a cause.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 71 · Validation and radar performance validation

Evidence that the integrated system meets user needs in the intended environment.

**Everyday example** — A cart counter passes bench checks, then staff test it in a busy aisle.

**In the radar chain** — After verification, run representative routes with shelving, stops and turns. Check whether operators receive usable measurements under actual conditions.

**Worked example** — In 50 occupied visits the system recognises 48, or 96%. Of 10 visits with motionless occupants, only 8 are recognised, or 80%.

**Discussion · Why can aggregate performance mislead?** Frequent easy cases hide a weak subgroup. Ten visits also give limited precision.

**Verification** — Report counts and rates by scenario. Collect further independent stationary visits before drawing a deployment conclusion.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)

### 72 · Production testing

Repeatable checks on manufactured units for assembly faults and departures from acceptance limits.

**Everyday example** — A factory checks each weighing scale with the same known mass.

**In the radar chain** — At final test, inject a reference signal, verify channel mapping and measure gain and delay. Use a radiated check where antenna performance must be covered.

**Worked example** — A fixture takes 40 s for each initial check. At 90% utilisation it can run 3,600×0.9/40 = 81 checks per hour. If each unit averages 1.08 checks, output is 75 units/h.

**Discussion · Why track repeat checks?** Retests consume capacity and can conceal intermittent failures.

**Verification** — Run a reference unit at shift boundaries. Chart drift and preserve initial failures alongside retest results.

**Further reading** — [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)


<a id="lab9"></a>

### Lab 9 · Separate timing error from range bias

A cart moves away at 2 m/s. A reference records the position 50 ms later than each radar sample. The radar has a +0.03 m constant offset. Interpolate the reference to acquisition times within the common time interval.

```python
import numpy as np
t = np.arange(1,11)/10
radar = 5+2*t+.03
tr = np.r_[0., t+.05]
ref = 5+2*tr
naive = radar-ref[1:]
aligned = radar-np.interp(t,tr,ref)
print("Mean residuals (m)", np.round([naive.mean(), aligned.mean()], 3))
assert np.allclose(aligned, .03)
```

**Reference run**

```text
Mean residuals (m) [-0.07  0.03]
```

**Interpretation and next test** — Naive pairing reverses the sign of the apparent bias. Repeat with opposite motion. Timing-related displacement changes sign while a fixed range offset remains. Interpolation assumes adequate sampling and cannot repair an unknown clock offset.

## Integrated experiment

<a id="lab10"></a>

### Lab 10 · Recover a cart from a three-dimensional recording

Follow a single complex return through the complete spectral processing path. Use 100 fast samples at 2 MHz, 64 sweeps spaced 100 µs apart, eight simultaneous receivers at half-wavelength spacing, a slope of 2×10¹² Hz/s and wavelength 5 mm. The synthetic beat phase increases with range and sweep phase increases with receding speed. This separable model neglects intra-sweep Doppler, range migration, acceleration and multipath. The ground truth is 15 m, +1.5625 m/s and +30°. Thus the beat is 200 kHz, the Doppler frequency is 625 Hz and each adjacent receiver adds π/2 radians. We generate the record from these frequencies and recover the physical values from the axes.

```python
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
```

**Reference run**

```text
Bins 10 4
Range (m), speed (m/s), angle (deg) [15.      1.5625 30.0025]
```

**Interpretation and next test** — Power averaging avoids cancelling an off-axis return. Preserve the complex channel vector for angle estimation. This experiment assumes one dominant return. Selecting a maximum always returns a cell, including for noise alone. To declare presence, test cell powers against a validated threshold. Averaging eight powers changes the noise distribution, so the single-look threshold in Lab 7 needs recalibration.

## Worked check | From a correlation peak to a range reading

A simulated echo arrives at a receiver sampled at 100 million samples/s. The correlator reports a positive lag of 12 samples. A separate calibration measured 2 samples of internal delay. The test convention assigns positive lag to a delayed echo.

| Step | Calculation | Result |
|---|---|---|
| Sample interval | 1 / 100,000,000 s | 10 ns |
| Corrected lag | 12 − 2 samples | 10 samples |
| Round-trip travel time | 10 × 10 ns | 100 ns |
| Range for colocated transmitter and receiver | 300,000,000 m/s × 100 ns / 2 | 15 m |
| Error if calibration is omitted | 2 × 10 ns × 300,000,000 m/s / 2 | +3 m |

**What this checks.** A known input tests lag convention, units and delay correction. Here one whole lag step represents 1.5 m. An integer-only peak picker cannot demonstrate the earlier 0.20 m example tolerance across arbitrary ranges. Test intermediate delays and quantify estimation error before using that criterion. A single correct result at 15 m establishes neither range resolution nor field accuracy.

**Field cross-check.** At 2 m/s along the line of sight, a 50 ms timestamp mismatch alone produces a 0.10 m position difference. Check clocks and reference geometry before treating this discrepancy as a radar calibration error.

## Worked check | Two carts in one aisle

A 100 MHz FMCW sweep gives about 1.5 m nominal range resolution. Two carts are 0.6 m apart in range and nearly aligned in bearing. Their radial speeds differ by 0.30 m/s.

1. **Range.** A single broadened peak is plausible. Two carts need not produce two range peaks.
2. **Velocity.** At 5 mm wavelength and 50 ms coherent observation time, 0.30 m/s spans six nominal velocity resolution intervals. Inspect the Doppler slice at that range, assuming unambiguous speeds and stable motion.
3. **Detection.** If the weaker peak disappears after CFAR, compare its power with the estimated threshold and inspect the background cells for contamination.
4. **Tracking.** If both peaks survive but only one track remains, inspect measurement association and track initiation.
5. **Application.** An occupied indication may be correct even when the cart count is wrong. Test those requirements separately.


## Technical references and attribution

The starting text is the companion *Radar engineering field reference*. The numerical cases, Python implementations and outputs in this edition are original teaching examples. R1–R7 are the original reading list. R8–R14 extend it. Topic links point to background and related methods. Illustrative acceptance limits, hardware timings and scenarios are local to the exercises.

- [R1 · MathWorks — Radar equation](https://www.mathworks.com/help/radar/ug/radar-equation.html) — Power terms, assumptions and MATLAB calculations for monostatic radar.
- [R2 · Texas Instruments — Programming chirp parameters](https://www.ti.com/lit/an/swra553a/swra553a.pdf) — FMCW timing, example configurations and hardware constraints. See §5.4 for a timing calculation.
- [R3 · MathWorks — CFAR detectors](https://www.mathworks.com/help/phased/ug/constant-false-alarm-rate-cfar-detectors.html) — Cell averaging, adaptive thresholds and detector comparisons. Lab 7 uses a separate NumPy simulation.
- [R4 · MathWorks — Radar data cube](https://www.mathworks.com/help/phased/gs/radar-data-cube.html) — Fast time, slow time and spatial axes. Lab 4 adapts the dimension-reordering idea.
- [R5 · MathWorks — Channelizer](https://ch.mathworks.com/help/dsphdl/ref/channelizer.html) — Polyphase implementation and links to hardware models. Spectrum inspection alone does not implement a filter bank.
- [R6 · ESA Navipedia — RTK standards](https://gssc.esa.int/navipedia/index.php/RTK_Standards) — Correction message standards. Complement with R14 for positioning principles.
- [R7 · NASA Systems Engineering Handbook](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf) — Requirements, integration, verification and validation. The handbook gives process guidance and engineering examples.
- [R8 · SciPy · Correlation and matched filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlate.html) — Cross-correlation convention and a matched-filter example. The labs require only NumPy.
- [R9 · MathWorks · LFM pulse waveforms](https://www.mathworks.com/help/phased/ug/linear-frequency-modulated-pulse-waveforms.html) — Swept pulse parameters and waveform behaviour.
- [R10 · MathWorks · Beamforming overview](https://www.mathworks.com/help/phased/ug/beamforming-concepts.html) — Spatial weights and directional response.
- [R11 · MathWorks · Virtual arrays](https://www.mathworks.com/help/radar/ug/increasing-angular-resolution-virtual-arrays-mimo.html) — Distinguishable transmissions and virtual element geometry.
- [R12 · MathWorks · Linear Kalman filters](https://www.mathworks.com/help/fusion/ug/linear-kalman-filters.html) — Prediction, uncertainty propagation and measurement updates.
- [R13 · scikit-learn · Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) — Group-based splits for data with shared subjects or sessions.
- [R14 · ESA Navipedia · RTK fundamentals](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals) — Carrier-phase positioning, ambiguity resolution and reference corrections.

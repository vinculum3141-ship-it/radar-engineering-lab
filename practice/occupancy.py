"""Simplified, synthetic FMCW baseband and range–Doppler processing.

This is an educational separable-tone model. It omits range migration,
within-chirp Doppler coupling, antenna patterns and real sensor effects.

Overview
--------
RadarConfig supplies the parameters; simulate() generates complex samples with
shape [chirp, fast-time sample]; range_doppler() converts those samples into
linear power [velocity, range]; and features() summarizes the resulting map.
analyze() combines these steps and reports the strongest map cell.

From the repository root, an optional demonstration (Python 3 and NumPy required):

    .venv/bin/python practice/occupancy.py --demo
    .venv/bin/python practice/occupancy.py --demo --scenario clutter --seed 2

The demonstration uses synthetic data. Map power is a normalized model value,
not calibrated received power. Neither the strongest cell nor these features
alone establish occupancy. In particular, a stationary person may be removed
with stationary clutter by slow-time mean subtraction. compare.py uses this
model to explore that trade-off; lab04.py and lab04b_axes_and_shift.py explore
related FFT axes and processing concepts.

The idle scenario contains stationary room returns and noise, not a model of
every unoccupied scene. Walking adds one moving return; clutter adds stationary
returns and elevated noise, but no walking return. The model omits multipath,
realistic human signatures, range migration, within-chirp Doppler coupling,
antenna patterns and hardware effects; results are not field validation.
"""
import argparse
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class RadarConfig:
    """Synthetic radar configuration in Hz, seconds, metres and sample counts."""
    carrier_hz: float = 60e9
    bandwidth_hz: float = 1e9
    sample_rate_hz: float = 2e6
    samples: int = 200
    chirps: int = 64
    chirp_interval_s: float = 150e-6
    propagation_m_s: float = 299_792_458.0

    @property
    def chirp_duration_s(self):
        return self.samples / self.sample_rate_hz

    @property
    def slope_hz_s(self):
        return self.bandwidth_hz / self.chirp_duration_s

    @property
    def wavelength_m(self):
        return self.propagation_m_s / self.carrier_hz


CONFIG = RadarConfig()
SCENARIOS = ("idle", "walking", "clutter")


def simulate(scenario="walking", seed=1, config=CONFIG):
    """Generate synthetic complex samples with shape (chirps, samples).

    The seed makes the random scene and noise repeatable. A positive velocity
    produces positive slow-time phase progression in this model's convention.
    `scenario` selects stationary room returns only (idle), one additional
    moving return (walking), or additional stationary returns and noise (clutter).
    """
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {scenario}")
    rng = np.random.default_rng(seed)
    fast = np.arange(config.samples)[None, :] / config.sample_rate_hz
    slow = np.arange(config.chirps)[:, None] * config.chirp_interval_s
    signal = np.zeros((config.chirps, config.samples), dtype=complex)

    def add_return(distance, velocity, amplitude):
        nonlocal signal
        # Fast-time beat encodes range; slow-time phase progression encodes velocity.
        beat_hz = 2 * config.slope_hz_s * distance / config.propagation_m_s
        doppler_hz = 2 * velocity / config.wavelength_m
        phase = rng.uniform(0, 2 * np.pi)
        signal += amplitude * np.exp(1j * (2 * np.pi * (beat_hz * fast + doppler_hz * slow) + phase))

    # Static reflections from the room are present in every scenario.
    for distance in (1.1, 4.7, 8.8):
        add_return(distance + rng.uniform(-0.15, 0.15), 0, rng.uniform(0.12, 0.28))
    if scenario == "walking":
        add_return(rng.uniform(2.0, 7.5), rng.choice([-1, 1]) * rng.uniform(0.65, 1.65),
                   rng.uniform(0.75, 1.15))
    elif scenario == "clutter":
        # Artificial stress case with elevated broadband noise and static returns.
        for _ in range(10):
            add_return(rng.uniform(1, 10), 0, rng.uniform(0.2, 0.65))
    noise = rng.uniform(0.07, 0.13) if scenario != "clutter" else rng.uniform(0.9, 1.4)
    signal += noise * (rng.normal(size=signal.shape) + 1j * rng.normal(size=signal.shape)) / np.sqrt(2)
    return signal


def range_doppler(samples, config=CONFIG):
    """Return (power, ranges, velocity) from finite complex sample data.

    Input shape is (chirps, samples); power has shape
    (chirps, samples // 2). Range is in metres, velocity in metres/second,
    and power is normalized linear model power, not an absolute power in watts.
    Positive velocities correspond to positive slow-time frequency under the
    sign convention used by simulate().
    """
    samples = np.asarray(samples)
    if samples.shape != (config.chirps, config.samples) or not np.isfinite(samples).all():
        raise ValueError("Expected finite complex samples with shape (chirps, samples)")
    # Axis 0 is slow time (velocity); axis 1 is fast time (beat/range).
    window = np.hanning(config.chirps)[:, None] * np.hanning(config.samples)[None, :]
    spectrum = np.fft.fftshift(np.fft.fft2(samples * window), axes=0)
    # Keep non-negative beat bins below fast-time Nyquist; divide by the window
    # sum to normalize the coherent amplitude of an exact-bin unit tone.
    spectrum = spectrum[:, :config.samples // 2] / window.sum()
    power = np.abs(spectrum) ** 2
    beat = np.fft.rfftfreq(config.samples, d=1 / config.sample_rate_hz)[:config.samples // 2]
    ranges = config.propagation_m_s * beat / (2 * config.slope_hz_s)
    velocity = np.fft.fftshift(np.fft.fftfreq(config.chirps, d=config.chirp_interval_s)) * config.wavelength_m / 2
    return power, ranges, velocity


def features(power, ranges, velocity):
    """Extract frame-level map statistics; these are not an occupancy decision.

    log_energy is log10 total map power; log_peak_ratio is log10 of the peak
    divided by the whole-map median. moving_fraction is the power fraction at
    |velocity| > 0.4 m/s. range_centroid_m is the power-weighted range, and
    velocity_rms_m_s is the power-weighted RMS velocity. Small floors avoid
    division by zero or log10(0); they are not physical noise calibrations.
    """
    total = max(float(power.sum()), 1e-15)
    peak = float(power.max())
    median = max(float(np.median(power)), 1e-15)
    moving = np.abs(velocity) > 0.4
    return {
        "log_energy": float(np.log10(total)),
        "log_peak_ratio": float(np.log10(max(peak, 1e-15) / median)),
        "moving_fraction": float(power[moving].sum() / total),
        "range_centroid_m": float((power.sum(axis=0) * ranges).sum() / total),
        "velocity_rms_m_s": float(np.sqrt((power.sum(axis=1) * velocity**2).sum() / total)),
    }


FEATURE_NAMES = ("log_energy", "log_peak_ratio", "moving_fraction", "range_centroid_m", "velocity_rms_m_s")


def analyze(scenario="walking", seed=1):
    """Return the map, axes, features and strongest-cell coordinates for a scene.

    The returned dictionary contains power, ranges, velocity, features,
    peak_range_m and peak_velocity_m_s. The peak is not a detection decision.
    """
    power, ranges, velocity = range_doppler(simulate(scenario, seed))
    row, col = np.unravel_index(np.argmax(power), power.shape)
    return {
        "power": power, "ranges": ranges, "velocity": velocity,
        "features": features(power, ranges, velocity),
        "peak_range_m": float(ranges[col]), "peak_velocity_m_s": float(velocity[row]),
    }


def main():
    """Optionally display a summary of one reproducible synthetic scene."""
    parser = argparse.ArgumentParser(description="Explore a synthetic FMCW range–Doppler scene.")
    parser.add_argument("--demo", action="store_true", help="print a scene and feature summary")
    parser.add_argument("--scenario", choices=SCENARIOS, default="walking", help="synthetic scene")
    parser.add_argument("--seed", type=int, default=1, help="non-negative random seed (default: 1)")
    args = parser.parse_args()
    if args.seed < 0:
        parser.error("--seed must be non-negative")
    if not args.demo:
        parser.print_help()
        return 0

    result = analyze(args.scenario, args.seed)
    print(f"Synthetic scene: {args.scenario}; seed: {args.seed}")
    print(f"Power map shape [velocity, range]: {result['power'].shape}")
    print(f"Strongest cell: range {result['peak_range_m']:.4f} m, "
          f"velocity {result['peak_velocity_m_s']:+.4f} m/s")
    print("Features (linear model power; log values are base 10):")
    for name in FEATURE_NAMES:
        print(f"  {name}: {result['features'][name]:.6g}")
    print("A strongest cell and these features alone do not establish occupancy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

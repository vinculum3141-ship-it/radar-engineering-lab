"""Simplified, synthetic FMCW baseband and range–Doppler processing.

This is an educational separable-tone model. It omits range migration,
within-chirp Doppler coupling, antenna patterns and real sensor effects.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class RadarConfig:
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
    """Return complex samples indexed by chirp and fast-time sample."""
    if scenario not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {scenario}")
    rng = np.random.default_rng(seed)
    fast = np.arange(config.samples)[None, :] / config.sample_rate_hz
    slow = np.arange(config.chirps)[:, None] * config.chirp_interval_s
    signal = np.zeros((config.chirps, config.samples), dtype=complex)

    def add_return(distance, velocity, amplitude):
        nonlocal signal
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
    """Return linear power [velocity, range], range in metres, velocity in m/s."""
    samples = np.asarray(samples)
    if samples.shape != (config.chirps, config.samples) or not np.isfinite(samples).all():
        raise ValueError("Expected finite complex samples with shape (chirps, samples)")
    window = np.hanning(config.chirps)[:, None] * np.hanning(config.samples)[None, :]
    spectrum = np.fft.fftshift(np.fft.fft2(samples * window), axes=0)
    # Positive beat frequencies below the fast-time Nyquist frequency.
    spectrum = spectrum[:, :config.samples // 2] / window.sum()
    power = np.abs(spectrum) ** 2
    beat = np.fft.rfftfreq(config.samples, d=1 / config.sample_rate_hz)[:config.samples // 2]
    ranges = config.propagation_m_s * beat / (2 * config.slope_hz_s)
    velocity = np.fft.fftshift(np.fft.fftfreq(config.chirps, d=config.chirp_interval_s)) * config.wavelength_m / 2
    return power, ranges, velocity


def features(power, ranges, velocity):
    """Extract frame-level statistics for the anomaly model."""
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
    power, ranges, velocity = range_doppler(simulate(scenario, seed))
    row, col = np.unravel_index(np.argmax(power), power.shape)
    return {
        "power": power, "ranges": ranges, "velocity": velocity,
        "features": features(power, ranges, velocity),
        "peak_range_m": float(ranges[col]), "peak_velocity_m_s": float(velocity[row]),
    }

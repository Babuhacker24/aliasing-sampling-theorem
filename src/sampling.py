"""
Sampling Module

Utilities for sampling continuous-time signals at various rates.
Demonstrates the Nyquist-Shannon Sampling Theorem.
"""

import numpy as np
from typing import Tuple, Union


def sample_signal(
    t_continuous: np.ndarray,
    signal_continuous: np.ndarray,
    sampling_rate: float,
    return_indices: bool = False
) -> Union[Tuple[np.ndarray, np.ndarray], Tuple[np.ndarray, np.ndarray, np.ndarray]]:
    """
    Sample a continuous signal at a specified sampling rate.

    This function takes a continuous signal (represented as high-resolution samples)
    and extracts samples at a lower sampling rate, illustrating the sampling process.

    Args:
        t_continuous: Time vector of the continuous signal (high resolution)
        signal_continuous: Signal values at each time point
        sampling_rate: Desired sampling rate in Hz
        return_indices: If True, also return the indices of sampled points

    Returns:
        If return_indices=False:
            Tuple of (sampled_time, sampled_signal)
        If return_indices=True:
            Tuple of (sampled_time, sampled_signal, sample_indices)

    Example:
        >>> t_cont, x_cont = signal_generator.generate_sine_wave(5, 2)
        >>> t_samp, x_samp = sample_signal(t_cont, x_cont, sampling_rate=8)
        >>> # Creates samples of the 5 Hz sine at 8 Hz (undersampling)
    """
    sampling_period = 1.0 / sampling_rate

    # Find indices where we should sample
    sample_indices = np.where(t_continuous % sampling_period < np.diff(t_continuous)[0])[0]

    # More reliable approach: create new time vector at sampling rate
    duration = t_continuous[-1]
    num_samples = int(np.ceil(duration * sampling_rate))
    t_sampled = np.arange(num_samples) / sampling_rate
    t_sampled = t_sampled[t_sampled <= duration]

    # Interpolate signal values at sampled times
    signal_sampled = np.interp(t_sampled, t_continuous, signal_continuous)

    if return_indices:
        return t_sampled, signal_sampled, sample_indices
    return t_sampled, signal_sampled


def get_sampling_points(
    duration: float,
    sampling_rate: float
) -> Tuple[np.ndarray, int]:
    """
    Generate sampling time points for a given duration and rate.

    Args:
        duration: Duration in seconds
        sampling_rate: Sampling rate in Hz

    Returns:
        Tuple of (time_points, num_samples)
    """
    num_samples = int(np.ceil(duration * sampling_rate))
    time_points = np.arange(num_samples) / sampling_rate
    return time_points, num_samples


def calculate_nyquist_rate(max_frequency: float) -> float:
    """
    Calculate the Nyquist rate for a signal.

    Mathematical definition: f_Nyquist = 2 * f_max

    Args:
        max_frequency: Maximum frequency component in the signal (Hz)

    Returns:
        Nyquist rate in Hz

    Example:
        >>> nyquist = calculate_nyquist_rate(5)  # For a 5 Hz signal
        >>> print(nyquist)  # Output: 10.0
    """
    return 2 * max_frequency


def is_nyquist_satisfied(
    sampling_rate: float,
    max_frequency: float,
    tolerance: float = 1e-6
) -> bool:
    """
    Check if a sampling rate satisfies the Nyquist criterion.

    Nyquist criterion: f_s >= 2 * f_max

    Args:
        sampling_rate: Actual sampling rate in Hz
        max_frequency: Maximum frequency in the signal (Hz)
        tolerance: Small tolerance for floating point comparison

    Returns:
        True if Nyquist criterion is satisfied, False otherwise
    """
    nyquist_rate = calculate_nyquist_rate(max_frequency)
    return sampling_rate >= (nyquist_rate - tolerance)


def classify_sampling(
    sampling_rate: float,
    max_frequency: float,
    tolerance: float = 1e-6
) -> str:
    """
    Classify a sampling scenario as oversampling, at-Nyquist, or undersampling.

    Args:
        sampling_rate: Actual sampling rate in Hz
        max_frequency: Maximum frequency in the signal (Hz)
        tolerance: Small tolerance for floating point comparison

    Returns:
        One of: "oversampling", "at_nyquist", "undersampling"
    """
    nyquist_rate = calculate_nyquist_rate(max_frequency)
    ratio = sampling_rate / nyquist_rate

    if ratio < 1 - tolerance:
        return "undersampling"
    elif ratio < 1 + tolerance:
        return "at_nyquist"
    else:
        return "oversampling"


def create_sampling_scenarios(
    max_frequency: float,
    duration: float = 1.0
) -> dict:
    """
    Create a set of sampling scenarios: undersampling, at-Nyquist, and oversampling.

    Args:
        max_frequency: Maximum frequency in the signal (Hz)
        duration: Duration of signal (seconds)

    Returns:
        Dictionary with keys 'undersampling', 'at_nyquist', 'oversampling'
        Each value is a tuple (sampling_rate, time_vector, description)

    Example:
        >>> scenarios = create_sampling_scenarios(5)
        >>> for name, (fs, t, desc) in scenarios.items():
        ...     print(f"{name}: {desc}")
    """
    nyquist_rate = calculate_nyquist_rate(max_frequency)

    scenarios = {
        'undersampling': (
            int(nyquist_rate * 0.75),  # 1.5 * f_max
            np.linspace(0, duration, int(nyquist_rate * 0.75 * duration), endpoint=False),
            f"Undersampling at {int(nyquist_rate * 0.75)} Hz (75% of Nyquist)"
        ),
        'at_nyquist': (
            int(nyquist_rate),
            np.linspace(0, duration, int(nyquist_rate * duration), endpoint=False),
            f"At Nyquist rate {int(nyquist_rate)} Hz"
        ),
        'oversampling': (
            int(nyquist_rate * 2),
            np.linspace(0, duration, int(nyquist_rate * 2 * duration), endpoint=False),
            f"Oversampling at {int(nyquist_rate * 2)} Hz (200% of Nyquist)"
        ),
    }

    return scenarios


def analyze_aliasing(
    signal_frequency: float,
    sampling_rate: float
) -> dict:
    """
    Analyze aliasing effects for a sinusoid.

    For a sinusoid at frequency f_0 sampled at rate f_s, the apparent frequency
    is determined by frequency folding.

    Args:
        signal_frequency: Frequency of the signal in Hz
        sampling_rate: Sampling rate in Hz

    Returns:
        Dictionary with aliasing analysis:
        - 'original_frequency': Input signal frequency
        - 'sampling_rate': Sampling rate
        - 'nyquist_frequency': f_s / 2
        - 'is_aliased': Boolean indicating if aliasing occurs
        - 'aliased_frequency': The apparent frequency after sampling
        - 'folding_count': Number of times the frequency was folded
    """
    nyquist_freq = sampling_rate / 2

    # Normalize frequency to [0, f_s]
    normalized_freq = signal_frequency % sampling_rate

    # Fold back if > Nyquist
    if normalized_freq > nyquist_freq:
        aliased_freq = sampling_rate - normalized_freq
        is_aliased = signal_frequency != aliased_freq
    else:
        aliased_freq = normalized_freq
        is_aliased = signal_frequency != normalized_freq

    return {
        'original_frequency': signal_frequency,
        'sampling_rate': sampling_rate,
        'nyquist_frequency': nyquist_freq,
        'is_aliased': is_aliased,
        'aliased_frequency': aliased_freq,
        'below_nyquist': signal_frequency <= nyquist_freq,
    }

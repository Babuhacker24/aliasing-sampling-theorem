"""
Signal Generation Module

Utilities for generating various continuous-time signals for sampling demonstrations.
"""

import numpy as np
from typing import Tuple, Union


def generate_sine_wave(
    frequency: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0,
    phase: float = 0.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a continuous-time sine wave.

    Args:
        frequency: Frequency of the sine wave in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz (for evaluation points)
        amplitude: Amplitude of the sine wave
        phase: Phase shift in radians

    Returns:
        Tuple of (time vector, signal values)

    Example:
        >>> t, x = generate_sine_wave(frequency=5, duration=2)
        >>> # This creates a 5 Hz sine wave sampled at 1000 Hz over 2 seconds
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = amplitude * np.sin(2 * np.pi * frequency * t + phase)
    return t, signal


def generate_cosine_wave(
    frequency: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0,
    phase: float = 0.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a continuous-time cosine wave.

    Args:
        frequency: Frequency of the cosine wave in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz
        amplitude: Amplitude of the cosine wave
        phase: Phase shift in radians

    Returns:
        Tuple of (time vector, signal values)
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = amplitude * np.cos(2 * np.pi * frequency * t + phase)
    return t, signal


def generate_composite_signal(
    components: list,
    duration: float,
    sampling_rate: float = 1000
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a composite signal as a sum of multiple sine waves.

    Args:
        components: List of tuples (frequency, amplitude, phase) for each component
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz

    Returns:
        Tuple of (time vector, composite signal)

    Example:
        >>> components = [(5, 1.0, 0), (15, 0.5, np.pi/4)]
        >>> t, x = generate_composite_signal(components, duration=2)
        # Creates a 5 Hz and 15 Hz signal combined
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = np.zeros_like(t)

    for frequency, amplitude, phase in components:
        signal += amplitude * np.sin(2 * np.pi * frequency * t + phase)

    return t, signal


def generate_chirp_signal(
    f_start: float,
    f_end: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a chirp signal (frequency sweep).

    Args:
        f_start: Starting frequency in Hz
        f_end: Ending frequency in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz
        amplitude: Amplitude of the chirp

    Returns:
        Tuple of (time vector, signal values)

    Example:
        >>> t, x = generate_chirp_signal(f_start=1, f_end=20, duration=3)
        # Frequency sweeps from 1 Hz to 20 Hz over 3 seconds
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)

    # Instantaneous frequency
    f_inst = f_start + (f_end - f_start) * t / duration

    # Phase: integral of 2*pi*f(t)
    phase = 2 * np.pi * (f_start * t + (f_end - f_start) * t**2 / (2 * duration))

    signal = amplitude * np.sin(phase)
    return t, signal


def generate_square_wave(
    frequency: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0,
    duty_cycle: float = 0.5
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a square wave (approximated with high frequency harmonics).

    Args:
        frequency: Fundamental frequency in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz
        amplitude: Amplitude of the square wave
        duty_cycle: Duty cycle (0 to 1), default 0.5 for 50% duty cycle

    Returns:
        Tuple of (time vector, signal values)

    Note:
        A true square wave is band-limited only when truncated to a finite
        number of harmonics. This implementation uses harmonics up to 9*frequency.
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = np.zeros_like(t)

    # Square wave Fourier series (odd harmonics only)
    for n in range(1, 10, 2):  # 1st, 3rd, 5th, ... 9th harmonic
        signal += (4 * amplitude / (n * np.pi)) * np.sin(2 * np.pi * n * frequency * t)

    return t, signal


def generate_triangular_wave(
    frequency: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a triangular wave (approximated with harmonics).

    Args:
        frequency: Fundamental frequency in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz
        amplitude: Amplitude of the triangular wave

    Returns:
        Tuple of (time vector, signal values)
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = np.zeros_like(t)

    # Triangular wave Fourier series (odd harmonics only)
    for n in range(1, 10, 2):
        signal += (8 * amplitude / (n**2 * np.pi**2)) * np.sin(2 * np.pi * n * frequency * t)

    return t, signal


def generate_sawtooth_wave(
    frequency: float,
    duration: float,
    sampling_rate: float = 1000,
    amplitude: float = 1.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Generate a sawtooth wave (approximated with harmonics).

    Args:
        frequency: Fundamental frequency in Hz
        duration: Duration of the signal in seconds
        sampling_rate: Sampling rate for time vector in Hz
        amplitude: Amplitude of the sawtooth wave

    Returns:
        Tuple of (time vector, signal values)
    """
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    signal = np.zeros_like(t)

    # Sawtooth wave Fourier series (all harmonics)
    for n in range(1, 20):
        signal += (-1)**(n+1) * (2 * amplitude / (n * np.pi)) * np.sin(2 * np.pi * n * frequency * t)

    return t, signal


def get_max_frequency(components: list = None) -> float:
    """
    Calculate the maximum frequency in a signal.

    Args:
        components: List of (frequency, amplitude, phase) tuples.
                   If None, returns None.

    Returns:
        Maximum frequency, or None if components is empty
    """
    if not components:
        return None
    return max(freq for freq, _, _ in components)


def get_nyquist_rate(max_frequency: float) -> float:
    """
    Calculate the Nyquist rate for a given maximum frequency.

    Mathematical: f_Nyquist = 2 * f_max

    Args:
        max_frequency: Maximum frequency component in Hz

    Returns:
        Nyquist rate in Hz (minimum sampling rate for perfect reconstruction)
    """
    return 2 * max_frequency

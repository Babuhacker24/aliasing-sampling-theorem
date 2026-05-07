"""
Frequency Analysis Module

FFT and frequency-domain analysis utilities for understanding
how aliasing manifests in the frequency domain.
"""

import numpy as np
from scipy import signal
from typing import Tuple


def compute_fft(
    signal_values: np.ndarray,
    sampling_rate: float = 1.0,
    zero_pad: int = 0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute the Fast Fourier Transform of a signal.

    Args:
        signal_values: Input signal (time-domain samples)
        sampling_rate: Sampling rate in Hz
        zero_pad: Number of zeros to pad (for higher frequency resolution)

    Returns:
        Tuple of (frequencies, magnitudes)
        Frequencies are in Hz, magnitudes are absolute values normalized by signal length

    Example:
        >>> freqs, mags = compute_fft(signal, sampling_rate=1000)
        >>> # freqs: frequency axis in Hz
        >>> # mags: magnitude spectrum
    """
    N = len(signal_values)

    if zero_pad > 0:
        N_padded = N + zero_pad
        signal_padded = np.concatenate([signal_values, np.zeros(zero_pad)])
    else:
        N_padded = N
        signal_padded = signal_values

    # Compute FFT
    fft_values = np.fft.fft(signal_padded)

    # Compute frequencies
    frequencies = np.fft.fftfreq(N_padded, 1.0 / sampling_rate)

    # Magnitude spectrum (one-sided)
    magnitudes = np.abs(fft_values) / N

    # Return only positive frequencies
    positive_freq_idx = frequencies >= 0
    frequencies = frequencies[positive_freq_idx]
    magnitudes = magnitudes[positive_freq_idx]

    # Double the magnitude for positive frequencies (except DC and Nyquist)
    magnitudes[1:-1] *= 2

    return frequencies, magnitudes


def compute_power_spectrum(
    signal_values: np.ndarray,
    sampling_rate: float = 1.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute the power spectrum of a signal.

    Power spectrum = magnitude^2 (represents energy)

    Args:
        signal_values: Input signal
        sampling_rate: Sampling rate in Hz

    Returns:
        Tuple of (frequencies, power)
    """
    frequencies, magnitudes = compute_fft(signal_values, sampling_rate)
    power = magnitudes ** 2
    return frequencies, power


def compute_db_spectrum(
    signal_values: np.ndarray,
    sampling_rate: float = 1.0,
    ref: float = 1.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute the magnitude spectrum in decibels (dB).

    Useful for visualizing signals with wide dynamic range.

    Args:
        signal_values: Input signal
        sampling_rate: Sampling rate in Hz
        ref: Reference value for dB calculation

    Returns:
        Tuple of (frequencies, magnitude in dB)
    """
    frequencies, magnitudes = compute_fft(signal_values, sampling_rate)

    # Avoid log(0)
    magnitudes = np.maximum(magnitudes, 1e-10)

    # Convert to dB: 20 * log10(magnitude / reference)
    magnitude_db = 20 * np.log10(magnitudes / ref)

    return frequencies, magnitude_db


def get_frequency_peaks(
    frequencies: np.ndarray,
    magnitudes: np.ndarray,
    num_peaks: int = 5,
    prominence: float = 0.1
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Find the most significant peaks in the frequency spectrum.

    Args:
        frequencies: Frequency axis
        magnitudes: Magnitude spectrum
        num_peaks: Number of peaks to return
        prominence: Minimum prominence for peak detection (0-1 scale)

    Returns:
        Tuple of (peak_frequencies, peak_magnitudes)
    """
    # Find peaks
    peaks, properties = signal.find_peaks(
        magnitudes,
        prominence=prominence * np.max(magnitudes)
    )

    if len(peaks) == 0:
        return np.array([]), np.array([])

    # Sort by magnitude (descending) and get top num_peaks
    sorted_idx = np.argsort(magnitudes[peaks])[-num_peaks:]
    sorted_idx = sorted_idx[::-1]  # Descending order

    peak_frequencies = frequencies[peaks[sorted_idx]]
    peak_magnitudes = magnitudes[peaks[sorted_idx]]

    return peak_frequencies, peak_magnitudes


def analyze_frequency_content(
    signal_values: np.ndarray,
    sampling_rate: float
) -> dict:
    """
    Comprehensive frequency analysis of a signal.

    Args:
        signal_values: Input signal
        sampling_rate: Sampling rate in Hz

    Returns:
        Dictionary with analysis results:
        - 'frequencies': Frequency axis
        - 'magnitudes': Magnitude spectrum
        - 'peak_frequencies': Most significant frequency peaks
        - 'peak_magnitudes': Magnitudes at peaks
        - 'max_frequency': Highest peak frequency
        - 'rms': RMS value of the signal
        - 'peak': Peak absolute value
    """
    frequencies, magnitudes = compute_fft(signal_values, sampling_rate)

    peak_freqs, peak_mags = get_frequency_peaks(frequencies, magnitudes, num_peaks=5)

    analysis = {
        'frequencies': frequencies,
        'magnitudes': magnitudes,
        'peak_frequencies': peak_freqs,
        'peak_magnitudes': peak_mags,
        'max_frequency': peak_freqs[0] if len(peak_freqs) > 0 else 0,
        'rms': np.sqrt(np.mean(signal_values ** 2)),
        'peak': np.max(np.abs(signal_values)),
        'sampling_rate': sampling_rate,
    }

    return analysis


def compare_spectra(
    signal1: np.ndarray,
    signal2: np.ndarray,
    fs1: float,
    fs2: float
) -> dict:
    """
    Compare the frequency spectra of two signals.

    Useful for comparing original vs sampled signals.

    Args:
        signal1: First signal
        signal2: Second signal
        fs1: Sampling rate of first signal (Hz)
        fs2: Sampling rate of second signal (Hz)

    Returns:
        Dictionary with comparison results
    """
    analysis1 = analyze_frequency_content(signal1, fs1)
    analysis2 = analyze_frequency_content(signal2, fs2)

    comparison = {
        'signal1': analysis1,
        'signal2': analysis2,
        'freq_shift': np.max(np.abs(analysis1['peak_frequencies'] - analysis2['peak_frequencies'])),
    }

    return comparison


def compute_windowed_fft(
    signal_values: np.ndarray,
    sampling_rate: float,
    window_name: str = 'hann'
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute FFT with windowing to reduce spectral leakage.

    Args:
        signal_values: Input signal
        sampling_rate: Sampling rate in Hz
        window_name: Window type ('hann', 'hamming', 'blackman', 'kaiser')

    Returns:
        Tuple of (frequencies, windowed magnitudes)
    """
    N = len(signal_values)

    # Apply window
    window = signal.get_window(window_name, N)
    windowed_signal = signal_values * window

    # Compute FFT
    fft_values = np.fft.fft(windowed_signal)
    frequencies = np.fft.fftfreq(N, 1.0 / sampling_rate)

    # Magnitude spectrum
    magnitudes = np.abs(fft_values) / (N * np.mean(window))

    # Return only positive frequencies
    positive_freq_idx = frequencies >= 0
    frequencies = frequencies[positive_freq_idx]
    magnitudes = magnitudes[positive_freq_idx]

    magnitudes[1:-1] *= 2

    return frequencies, magnitudes

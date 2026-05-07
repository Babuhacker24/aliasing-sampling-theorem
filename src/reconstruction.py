"""
Signal Reconstruction Module

Algorithms for reconstructing continuous signals from samples.
Demonstrates ideal and practical reconstruction methods.
"""

import numpy as np
from scipy.interpolate import interp1d
from scipy.signal import hann


def sinc_function(t: np.ndarray) -> np.ndarray:
    """
    Compute the sinc function: sinc(t) = sin(pi*t) / (pi*t).

    Handles the case where t=0 using the limit definition.

    Args:
        t: Input array

    Returns:
        sinc(t) values
    """
    # Avoid division by zero
    result = np.ones_like(t, dtype=float)
    nonzero = np.abs(t) > 1e-10

    result[nonzero] = np.sin(np.pi * t[nonzero]) / (np.pi * t[nonzero])

    return result


def reconstruct_sinc(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
    sampling_rate: float
) -> np.ndarray:
    """
    Reconstruct a continuous signal using ideal sinc interpolation.

    This is the ideal reconstruction according to the Whittaker-Shannon
    interpolation formula:

    x(t) = Σ x[n] * sinc(f_s * (t - n*T_s))

    where f_s is the sampling rate and T_s = 1/f_s is the sampling period.

    Args:
        t_sampled: Time points of the samples
        signal_sampled: Signal values at sampled times
        t_continuous: Time points where reconstruction is desired
        sampling_rate: Sampling rate in Hz

    Returns:
        Reconstructed signal at t_continuous points

    Note:
        This is computationally expensive for long signals. For efficiency,
        consider windowed sinc or limiting the number of terms.
    """
    sampling_period = 1.0 / sampling_rate
    reconstructed = np.zeros_like(t_continuous, dtype=float)

    # For each sample point
    for n, t_n in enumerate(t_sampled):
        # Compute sinc function for all reconstruction points
        sinc_arg = sampling_rate * (t_continuous - t_n)
        sinc_vals = sinc_function(sinc_arg)

        # Add contribution from this sample
        reconstructed += signal_sampled[n] * sinc_vals

    return reconstructed


def reconstruct_sinc_windowed(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
    sampling_rate: float,
    window_support: int = 10
) -> np.ndarray:
    """
    Reconstruct a signal using windowed sinc (practical version).

    Instead of using infinite sinc functions, we truncate them and apply
    a window. This is much more computationally efficient while still
    providing good reconstruction quality.

    Args:
        t_sampled: Time points of the samples
        signal_sampled: Signal values at sampled times
        t_continuous: Time points where reconstruction is desired
        sampling_rate: Sampling rate in Hz
        window_support: Number of sample periods on each side to include

    Returns:
        Reconstructed signal at t_continuous points
    """
    sampling_period = 1.0 / sampling_rate
    reconstructed = np.zeros_like(t_continuous, dtype=float)

    for n, t_n in enumerate(t_sampled):
        # Compute sinc function
        sinc_arg = sampling_rate * (t_continuous - t_n)

        # Apply window (only keep values close to t_n)
        window_range = window_support * sampling_period
        window_mask = np.abs(t_continuous - t_n) <= window_range

        sinc_vals = sinc_function(sinc_arg) * window_mask

        # Optionally apply Hann window for smoother truncation
        window = hann(len(sinc_vals))
        sinc_vals *= window

        reconstructed += signal_sampled[n] * sinc_vals

    return reconstructed


def reconstruct_linear(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
) -> np.ndarray:
    """
    Reconstruct a signal using linear interpolation.

    This is simpler than sinc but introduces more error, especially
    for signals with high-frequency content.

    Args:
        t_sampled: Time points of the samples
        signal_sampled: Signal values at sampled times
        t_continuous: Time points where reconstruction is desired

    Returns:
        Linearly interpolated signal
    """
    f = interp1d(t_sampled, signal_sampled, kind='linear', bounds_error=False, fill_value='extrapolate')
    return f(t_continuous)


def reconstruct_cubic_spline(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
) -> np.ndarray:
    """
    Reconstruct a signal using cubic spline interpolation.

    Better than linear, but still not as good as sinc for band-limited signals.

    Args:
        t_sampled: Time points of the samples
        signal_sampled: Signal values at sampled times
        t_continuous: Time points where reconstruction is desired

    Returns:
        Cubic-spline interpolated signal
    """
    f = interp1d(t_sampled, signal_sampled, kind='cubic', bounds_error=False, fill_value='extrapolate')
    return f(t_continuous)


def reconstruct_zero_order_hold(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
) -> np.ndarray:
    """
    Reconstruct a signal using zero-order hold (staircase).

    This holds each sample value until the next sample.
    Simple but introduces discontinuities.

    Args:
        t_sampled: Time points of the samples
        signal_sampled: Signal values at sampled times
        t_continuous: Time points where reconstruction is desired

    Returns:
        Zero-order hold reconstructed signal
    """
    reconstructed = np.zeros_like(t_continuous, dtype=float)

    for i, t in enumerate(t_continuous):
        # Find the index of the sample just before or at time t
        idx = np.searchsorted(t_sampled, t, side='right') - 1
        idx = np.clip(idx, 0, len(signal_sampled) - 1)
        reconstructed[i] = signal_sampled[idx]

    return reconstructed


def compute_reconstruction_error(
    signal_original: np.ndarray,
    signal_reconstructed: np.ndarray
) -> dict:
    """
    Compute various error metrics between original and reconstructed signals.

    Args:
        signal_original: Original signal
        signal_reconstructed: Reconstructed signal

    Returns:
        Dictionary with error metrics:
        - 'mse': Mean squared error
        - 'rmse': Root mean squared error
        - 'mae': Mean absolute error
        - 'max_error': Maximum absolute error
        - 'snr_db': Signal-to-noise ratio in dB
    """
    if len(signal_original) != len(signal_reconstructed):
        raise ValueError("Signals must have the same length")

    error = signal_original - signal_reconstructed

    mse = np.mean(error ** 2)
    rmse = np.sqrt(mse)
    mae = np.mean(np.abs(error))
    max_error = np.max(np.abs(error))

    # SNR in dB: 10 * log10(signal_power / error_power)
    signal_power = np.mean(signal_original ** 2)
    error_power = np.mean(error ** 2)
    snr_db = 10 * np.log10(signal_power / (error_power + 1e-10))

    return {
        'mse': mse,
        'rmse': rmse,
        'mae': mae,
        'max_error': max_error,
        'snr_db': snr_db,
    }


def compare_reconstruction_methods(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
    signal_original: np.ndarray
) -> dict:
    """
    Compare different reconstruction methods on the same signal.

    Args:
        t_sampled: Sampled times
        signal_sampled: Sampled signal
        t_continuous: Continuous time points
        signal_original: Original (ground truth) signal

    Returns:
        Dictionary with results for each method
    """
    methods = {
        'zero_order_hold': reconstruct_zero_order_hold,
        'linear': reconstruct_linear,
        'cubic_spline': reconstruct_cubic_spline,
        'sinc_windowed': reconstruct_sinc_windowed,
    }

    results = {}

    for method_name, method_func in methods.items():
        try:
            reconstructed = method_func(t_sampled, signal_sampled, t_continuous)
            error_metrics = compute_reconstruction_error(signal_original, reconstructed)
            results[method_name] = {
                'reconstructed': reconstructed,
                'errors': error_metrics,
            }
        except Exception as e:
            results[method_name] = {
                'error': str(e)
            }

    return results

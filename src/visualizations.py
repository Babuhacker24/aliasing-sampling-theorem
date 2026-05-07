"""
Visualization Module

Plotting utilities for creating publication-quality figures.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from typing import List, Tuple, Optional


def plot_time_domain(
    t: np.ndarray,
    signal: np.ndarray,
    title: str = "Signal in Time Domain",
    figsize: Tuple = (12, 4),
    show_grid: bool = True,
    color: str = 'b'
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Plot a signal in the time domain.

    Args:
        t: Time vector
        signal: Signal values
        title: Plot title
        figsize: Figure size
        show_grid: Whether to show grid
        color: Line color

    Returns:
        Tuple of (figure, axes)
    """
    fig, ax = plt.subplots(figsize=figsize)

    ax.plot(t, signal, color=color, linewidth=1.5)
    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Amplitude', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')

    if show_grid:
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    return fig, ax


def plot_frequency_domain(
    frequencies: np.ndarray,
    magnitudes: np.ndarray,
    title: str = "Magnitude Spectrum",
    figsize: Tuple = (12, 4),
    log_scale: bool = False,
    show_grid: bool = True
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Plot magnitude spectrum in the frequency domain.

    Args:
        frequencies: Frequency axis (Hz)
        magnitudes: Magnitude values
        title: Plot title
        figsize: Figure size
        log_scale: If True, use log scale for frequencies
        show_grid: Whether to show grid

    Returns:
        Tuple of (figure, axes)
    """
    fig, ax = plt.subplots(figsize=figsize)

    if log_scale:
        ax.loglog(frequencies, magnitudes, 'b-', linewidth=1.5)
        ax.set_xlabel('Frequency (Hz, log scale)', fontsize=12)
    else:
        ax.plot(frequencies, magnitudes, 'b-', linewidth=1.5)
        ax.set_xlabel('Frequency (Hz)', fontsize=12)

    ax.set_ylabel('Magnitude', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')

    if show_grid:
        ax.grid(True, alpha=0.3)

    plt.tight_layout()
    return fig, ax


def plot_sampled_signal(
    t_continuous: np.ndarray,
    signal_continuous: np.ndarray,
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    title: str = "Continuous and Sampled Signal",
    figsize: Tuple = (12, 5)
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Plot continuous signal with sample points overlaid.

    Args:
        t_continuous: Continuous time vector
        signal_continuous: Continuous signal
        t_sampled: Sampled time points
        signal_sampled: Sampled signal values
        title: Plot title
        figsize: Figure size

    Returns:
        Tuple of (figure, axes)
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Plot continuous signal
    ax.plot(t_continuous, signal_continuous, 'b-', linewidth=1.5, label='Continuous Signal', alpha=0.7)

    # Plot sample points
    ax.scatter(t_sampled, signal_sampled, color='red', s=50, zorder=5, label='Samples', marker='o')

    # Draw vertical lines to samples
    for t, s in zip(t_sampled, signal_sampled):
        ax.plot([t, t], [0, s], 'r--', alpha=0.3, linewidth=0.8)

    ax.set_xlabel('Time (s)', fontsize=12)
    ax.set_ylabel('Amplitude', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    return fig, ax


def plot_reconstruction_comparison(
    t_continuous: np.ndarray,
    signal_original: np.ndarray,
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    reconstructions: dict,
    title: str = "Reconstruction Methods Comparison",
    figsize: Tuple = (14, 8)
) -> Tuple[plt.Figure, list]:
    """
    Compare multiple reconstruction methods.

    Args:
        t_continuous: Continuous time vector
        signal_original: Original signal
        t_sampled: Sampled time points
        signal_sampled: Sampled values
        reconstructions: Dict with {method_name: reconstructed_signal}
        title: Plot title
        figsize: Figure size

    Returns:
        Tuple of (figure, axes list)
    """
    n_methods = len(reconstructions) + 1  # +1 for original
    fig, axes = plt.subplots(n_methods, 1, figsize=figsize)

    if n_methods == 1:
        axes = [axes]

    # Plot original signal
    axes[0].plot(t_continuous, signal_original, 'b-', linewidth=2, label='Original Signal')
    axes[0].scatter(t_sampled, signal_sampled, color='red', s=30, marker='o', label='Samples')
    axes[0].set_ylabel('Original', fontsize=11)
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    # Plot each reconstruction method
    for idx, (method_name, reconstructed) in enumerate(reconstructions.items(), start=1):
        axes[idx].plot(t_continuous, signal_original, 'b--', linewidth=1, alpha=0.5, label='Original')
        axes[idx].plot(t_continuous, reconstructed, 'g-', linewidth=1.5, label=f'Reconstructed ({method_name})')
        axes[idx].scatter(t_sampled, signal_sampled, color='red', s=20, marker='o', alpha=0.7)
        axes[idx].set_ylabel(method_name, fontsize=11)
        axes[idx].legend(fontsize=9)
        axes[idx].grid(True, alpha=0.3)

    axes[-1].set_xlabel('Time (s)', fontsize=12)
    fig.suptitle(title, fontsize=14, fontweight='bold', y=0.995)

    plt.tight_layout()
    return fig, axes


def plot_sampling_comparison(
    t_continuous: np.ndarray,
    signal_continuous: np.ndarray,
    sampling_scenarios: dict,
    title: str = "Comparison of Different Sampling Rates",
    figsize: Tuple = (15, 10)
) -> Tuple[plt.Figure, list]:
    """
    Compare the same signal sampled at different rates.

    Args:
        t_continuous: Continuous time vector
        signal_continuous: Continuous signal
        sampling_scenarios: Dict with {scenario_name: (fs, t_sampled, signal_sampled, description)}
        title: Plot title
        figsize: Figure size

    Returns:
        Tuple of (figure, axes list)
    """
    n_scenarios = len(sampling_scenarios)
    fig, axes = plt.subplots(n_scenarios, 1, figsize=figsize)

    if n_scenarios == 1:
        axes = [axes]

    for idx, (scenario_name, (t_sampled, signal_sampled, description)) in enumerate(sampling_scenarios.items()):
        ax = axes[idx]

        # Plot continuous signal
        ax.plot(t_continuous, signal_continuous, 'b-', linewidth=1.5, label='Continuous Signal', alpha=0.7)

        # Plot sampled signal
        ax.scatter(t_sampled, signal_sampled, color='red', s=40, zorder=5, label=f'Samples ({description})')

        # Draw stem plot
        ax.vlines(t_sampled, 0, signal_sampled, colors='red', linewidth=1, alpha=0.5)

        ax.set_ylabel('Amplitude', fontsize=11)
        ax.set_title(f"{scenario_name}: {description}", fontsize=12, fontweight='bold')
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)

    axes[-1].set_xlabel('Time (s)', fontsize=12)
    fig.suptitle(title, fontsize=14, fontweight='bold', y=0.995)

    plt.tight_layout()
    return fig, axes


def plot_time_frequency_comparison(
    scenarios: List[Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, str]],
    title: str = "Time and Frequency Domain Analysis",
    figsize: Tuple = (16, 12)
) -> Tuple[plt.Figure, list]:
    """
    Plot time and frequency domain side-by-side for multiple scenarios.

    Args:
        scenarios: List of tuples (t, signal, freqs, mags, description)
        title: Plot title
        figsize: Figure size

    Returns:
        Tuple of (figure, axes list)
    """
    n_scenarios = len(scenarios)
    fig, axes = plt.subplots(n_scenarios, 2, figsize=figsize)

    if n_scenarios == 1:
        axes = axes.reshape(1, -1)

    for idx, (t, signal, freqs, mags, description) in enumerate(scenarios):
        # Time domain
        ax_time = axes[idx, 0]
        ax_time.plot(t, signal, 'b-', linewidth=1.5)
        ax_time.scatter(t[::max(1, len(t)//20)], signal[::max(1, len(signal)//20)], color='red', s=20)
        ax_time.set_ylabel('Amplitude', fontsize=11)
        ax_time.set_title(f"Time Domain: {description}", fontsize=11, fontweight='bold')
        ax_time.grid(True, alpha=0.3)

        # Frequency domain
        ax_freq = axes[idx, 1]
        ax_freq.plot(freqs, mags, 'g-', linewidth=1.5)
        ax_freq.set_ylabel('Magnitude', fontsize=11)
        ax_freq.set_title(f"Frequency Domain: {description}", fontsize=11, fontweight='bold')
        ax_freq.grid(True, alpha=0.3)

        if idx == n_scenarios - 1:
            ax_time.set_xlabel('Time (s)', fontsize=11)
            ax_freq.set_xlabel('Frequency (Hz)', fontsize=11)

    fig.suptitle(title, fontsize=14, fontweight='bold')
    plt.tight_layout()
    return fig, axes


def plot_aliasing_effect(
    frequencies: np.ndarray,
    magnitude_original: np.ndarray,
    magnitude_sampled: np.ndarray,
    nyquist_freq: float,
    title: str = "Aliasing Effect in Frequency Domain",
    figsize: Tuple = (12, 6)
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Visualize how aliasing folds high frequencies into the baseband.

    Args:
        frequencies: Frequency axis
        magnitude_original: Original spectrum
        magnitude_sampled: Sampled spectrum
        nyquist_freq: Nyquist frequency (for reference)
        title: Plot title
        figsize: Figure size

    Returns:
        Tuple of (figure, axes)
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Plot original spectrum
    ax.plot(frequencies, magnitude_original, 'b-', linewidth=2, label='Original Spectrum')

    # Plot sampled spectrum
    ax.plot(frequencies, magnitude_sampled, 'r--', linewidth=2, label='Sampled Spectrum (Aliased)')

    # Mark Nyquist frequency
    ax.axvline(nyquist_freq, color='orange', linestyle='--', linewidth=2, label=f'Nyquist Frequency ({nyquist_freq:.1f} Hz)')

    # Shade the Nyquist band
    ax.axvspan(0, nyquist_freq, alpha=0.1, color='green', label='Nyquist Band')

    ax.set_xlabel('Frequency (Hz)', fontsize=12)
    ax.set_ylabel('Magnitude', fontsize=12)
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    return fig, ax


def save_figure(fig: plt.Figure, filename: str, dpi: int = 300):
    """
    Save a matplotlib figure to file.

    Args:
        fig: Matplotlib figure object
        filename: Output filename (should include extension)
        dpi: Resolution in dots per inch
    """
    fig.savefig(filename, dpi=dpi, bbox_inches='tight')
    print(f"Figure saved to {filename}")

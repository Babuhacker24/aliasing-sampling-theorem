"""
Animations Module

Create animations to visualize sampling, aliasing, and reconstruction.
Uses matplotlib animations for smooth, publication-quality output.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle
from typing import Tuple


def create_sampling_animation(
    t_continuous: np.ndarray,
    signal_continuous: np.ndarray,
    sampling_rate: float,
    output_file: str = None,
    fps: int = 30,
    duration: float = 3.0
) -> FuncAnimation:
    """
    Create an animation showing the sampling process.

    The animation shows:
    1. The continuous signal
    2. Sample points being "captured"
    3. The growing sampled signal

    Args:
        t_continuous: Continuous time vector
        signal_continuous: Continuous signal
        sampling_rate: Sampling rate in Hz
        output_file: If provided, save animation to this file
        fps: Frames per second
        duration: Animation duration in seconds

    Returns:
        FuncAnimation object
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # Calculate sampling points
    sampling_period = 1.0 / sampling_rate
    t_samples = np.arange(0, t_continuous[-1] + sampling_period, sampling_period)
    signal_samples = np.interp(t_samples, t_continuous, signal_continuous)

    num_frames = int(duration * fps)
    samples_per_frame = len(t_samples) / num_frames

    def animate(frame):
        ax1.clear()
        ax2.clear()

        # Determine which samples to show
        n_samples_to_show = int(frame * samples_per_frame)
        n_samples_to_show = min(n_samples_to_show, len(t_samples))

        # Top plot: Continuous signal with sampling points
        ax1.plot(t_continuous, signal_continuous, 'b-', linewidth=2, label='Continuous Signal')
        ax1.scatter(t_samples[:n_samples_to_show], signal_samples[:n_samples_to_show],
                   color='red', s=100, zorder=5, label=f'Samples ({n_samples_to_show})')

        # Show "active" sampling point
        if n_samples_to_show > 0:
            active_idx = min(n_samples_to_show - 1, len(t_samples) - 1)
            circle = Circle((t_samples[active_idx], signal_samples[active_idx]),
                          0.05, color='orange', fill=False, linewidth=2)
            ax1.add_patch(circle)

        ax1.set_xlabel('Time (s)', fontsize=11)
        ax1.set_ylabel('Amplitude', fontsize=11)
        ax1.set_title('Sampling Process', fontsize=12, fontweight='bold')
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(t_continuous[0], t_continuous[-1])
        ax1.set_ylim(signal_continuous.min() - 0.2, signal_continuous.max() + 0.2)

        # Bottom plot: Sampled signal only
        ax2.scatter(t_samples[:n_samples_to_show], signal_samples[:n_samples_to_show],
                   color='red', s=100, marker='o')
        ax2.vlines(t_samples[:n_samples_to_show], 0, signal_samples[:n_samples_to_show],
                  colors='red', linewidth=1.5, alpha=0.7)

        ax2.set_xlabel('Time (s)', fontsize=11)
        ax2.set_ylabel('Amplitude', fontsize=11)
        ax2.set_title(f'Sampled Signal ({n_samples_to_show} samples)', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim(t_continuous[0], t_continuous[-1])
        ax2.set_ylim(signal_continuous.min() - 0.2, signal_continuous.max() + 0.2)

        fig.suptitle(f'Sampling Rate: {sampling_rate:.1f} Hz | Frame: {frame+1}/{num_frames}',
                    fontsize=13, fontweight='bold')
        plt.tight_layout()

    anim = FuncAnimation(fig, animate, frames=num_frames, interval=1000/fps, repeat=True)

    if output_file:
        try:
            anim.save(output_file, writer='ffmpeg', fps=fps)
            print(f"Animation saved to {output_file}")
        except Exception as e:
            print(f"Could not save animation to {output_file}: {e}")

    return anim


def create_reconstruction_animation(
    t_sampled: np.ndarray,
    signal_sampled: np.ndarray,
    t_continuous: np.ndarray,
    signal_reconstructed: np.ndarray,
    output_file: str = None,
    fps: int = 30,
    duration: float = 4.0
) -> FuncAnimation:
    """
    Create an animation showing sinc interpolation reconstruction.

    Shows how individual sinc functions combine to reconstruct the signal.

    Args:
        t_sampled: Sampled time points
        signal_sampled: Sampled signal values
        t_continuous: Continuous time for reconstruction
        signal_reconstructed: Reconstructed signal
        output_file: If provided, save animation to this file
        fps: Frames per second
        duration: Animation duration in seconds

    Returns:
        FuncAnimation object
    """
    from . import reconstruction as recon

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    num_frames = min(len(t_sampled), int(duration * fps))
    sampling_rate = 1.0 / (t_sampled[1] - t_sampled[0]) if len(t_sampled) > 1 else 1.0

    def animate(frame):
        ax1.clear()
        ax2.clear()

        # Show contributing sinc functions
        n_sincs = min(frame + 1, len(t_sampled))

        reconstructed_partial = np.zeros_like(t_continuous)

        for n in range(n_sincs):
            sinc_arg = sampling_rate * (t_continuous - t_sampled[n])
            sinc_vals = recon.sinc_function(sinc_arg)
            sinc_contribution = signal_sampled[n] * sinc_vals

            reconstructed_partial += sinc_contribution

            # Plot individual sinc functions
            ax1.plot(t_continuous, sinc_contribution, '--', alpha=0.5, linewidth=1)

        # Sum of sinc functions
        ax1.plot(t_continuous, reconstructed_partial, 'r-', linewidth=2, label='Partial Reconstruction')
        ax1.scatter(t_sampled[:n_sincs], signal_sampled[:n_sincs], color='red', s=80, zorder=5)
        ax1.set_xlabel('Time (s)', fontsize=11)
        ax1.set_ylabel('Amplitude', fontsize=11)
        ax1.set_title(f'Sinc Functions ({n_sincs} terms)', fontsize=12, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        ax1.legend()

        # Comparison
        ax2.plot(t_continuous, signal_reconstructed, 'b-', linewidth=2, label='Full Reconstruction')
        ax2.plot(t_continuous, reconstructed_partial, 'r--', linewidth=2, label='Partial Reconstruction')
        ax2.scatter(t_sampled, signal_sampled, color='red', s=80, zorder=5, label='Samples')
        ax2.set_xlabel('Time (s)', fontsize=11)
        ax2.set_ylabel('Amplitude', fontsize=11)
        ax2.set_title('Reconstruction Convergence', fontsize=12, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        fig.suptitle(f'Sinc Interpolation Reconstruction | Frame: {frame+1}/{num_frames}',
                    fontsize=13, fontweight='bold')
        plt.tight_layout()

    anim = FuncAnimation(fig, animate, frames=num_frames, interval=1000/fps, repeat=True)

    if output_file:
        try:
            anim.save(output_file, writer='ffmpeg', fps=fps)
            print(f"Animation saved to {output_file}")
        except Exception as e:
            print(f"Could not save animation: {e}")

    return anim


def create_aliasing_animation(
    frequency_range: Tuple[float, float],
    sampling_rate: float,
    output_file: str = None,
    fps: int = 30,
    duration: float = 5.0
) -> FuncAnimation:
    """
    Create an animation showing aliasing as frequency increases.

    Shows how frequencies above Nyquist "fold back" as lower frequencies.

    Args:
        frequency_range: (f_min, f_max) range of frequencies to sweep
        sampling_rate: Sampling rate in Hz
        output_file: If provided, save animation to this file
        fps: Frames per second
        duration: Animation duration in seconds

    Returns:
        FuncAnimation object
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    nyquist = sampling_rate / 2
    num_frames = int(duration * fps)
    f_min, f_max = frequency_range

    def animate(frame):
        ax1.clear()
        ax2.clear()

        # Current frequency
        f_current = f_min + (f_max - f_min) * frame / num_frames

        # Generate signal at current frequency
        t = np.linspace(0, 2, 1000)
        signal = np.sin(2 * np.pi * f_current * t)

        # Sample signal
        t_sampled = np.arange(0, 2, 1.0/sampling_rate)
        signal_sampled = np.sin(2 * np.pi * f_current * t_sampled)

        # Calculate aliased frequency
        f_alias = f_current % sampling_rate
        if f_alias > nyquist:
            f_alias = sampling_rate - f_alias

        # Time domain
        ax1.plot(t, signal, 'b-', linewidth=1.5, alpha=0.5, label=f'Signal at {f_current:.1f} Hz')
        ax1.scatter(t_sampled, signal_sampled, color='red', s=40, zorder=5, label='Samples')
        ax1.set_xlabel('Time (s)', fontsize=11)
        ax1.set_ylabel('Amplitude', fontsize=11)
        ax1.set_title('Time Domain', fontsize=12, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Frequency representation
        ax2.axhline(f_current, color='blue', linewidth=2, label=f'Original: {f_current:.1f} Hz')
        ax2.axhline(f_alias, color='red', linewidth=2, label=f'Aliased: {f_alias:.1f} Hz')
        ax2.axvline(nyquist, color='orange', linestyle='--', linewidth=2, label=f'Nyquist: {nyquist:.1f} Hz')
        ax2.axhspan(0, nyquist, alpha=0.1, color='green', label='Nyquist Band')
        ax2.axhspan(nyquist, sampling_rate, alpha=0.1, color='red', alpha=0.05)

        ax2.set_xlim(-0.5, 1.5)
        ax2.set_ylim(f_min - 5, f_max + 5)
        ax2.set_xlabel('Index', fontsize=11)
        ax2.set_ylabel('Frequency (Hz)', fontsize=11)
        ax2.set_title('Frequency Folding', fontsize=12, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        fig.suptitle(f'Aliasing Effect: Frequency = {f_current:.1f} Hz, Fs = {sampling_rate:.1f} Hz | Frame {frame+1}/{num_frames}',
                    fontsize=13, fontweight='bold')
        plt.tight_layout()

    anim = FuncAnimation(fig, animate, frames=num_frames, interval=1000/fps, repeat=True)

    if output_file:
        try:
            anim.save(output_file, writer='ffmpeg', fps=fps)
            print(f"Animation saved to {output_file}")
        except Exception as e:
            print(f"Could not save animation: {e}")

    return anim

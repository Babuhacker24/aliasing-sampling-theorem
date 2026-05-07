"""
Basic Sampling Demonstration

This example shows the fundamental concepts of the Sampling Theorem:
- Generating a continuous signal
- Sampling at different rates
- Comparing time and frequency domain representations
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
import matplotlib.pyplot as plt
from src import signal_generator, sampling, frequency_analysis, visualizations


def main():
    """Run the basic sampling demonstration."""

    print("=" * 70)
    print("BASIC SAMPLING THEOREM DEMONSTRATION")
    print("=" * 70)

    # ========== 1. GENERATE A CONTINUOUS SIGNAL ==========
    print("\n[1] Generating a continuous signal...")

    # Create a 5 Hz sine wave sampled at high resolution (1000 Hz)
    signal_frequency = 5.0  # Hz
    duration = 2.0  # seconds
    sampling_rate_continuous = 1000  # Hz (for representing continuous signal)

    t_continuous, signal_continuous = signal_generator.generate_sine_wave(
        frequency=signal_frequency,
        duration=duration,
        sampling_rate=sampling_rate_continuous
    )

    print(f"   Signal frequency: {signal_frequency} Hz")
    print(f"   Duration: {duration} seconds")
    print(f"   Nyquist rate required: {2 * signal_frequency} Hz")
    print(f"   Continuous representation: {len(t_continuous)} samples at {sampling_rate_continuous} Hz")

    # ========== 2. SAMPLE AT DIFFERENT RATES ==========
    print("\n[2] Sampling at different rates...")

    nyquist_rate = sampling.calculate_nyquist_rate(signal_frequency)

    # Undersampling
    fs_under = 8.0  # Hz (below Nyquist of 10 Hz)
    t_under, signal_under = sampling.sample_signal(t_continuous, signal_continuous, fs_under)

    # At Nyquist rate
    fs_nyquist = nyquist_rate
    t_nyquist, signal_nyquist = sampling.sample_signal(t_continuous, signal_continuous, fs_nyquist)

    # Oversampling
    fs_over = 20.0  # Hz (above Nyquist)
    t_over, signal_over = sampling.sample_signal(t_continuous, signal_continuous, fs_over)

    print(f"   Undersampling: {fs_under} Hz ({sampling.classify_sampling(fs_under, signal_frequency)})")
    print(f"     → {len(t_under)} samples")
    print(f"   At Nyquist: {fs_nyquist} Hz ({sampling.classify_sampling(fs_nyquist, signal_frequency)})")
    print(f"     → {len(t_nyquist)} samples")
    print(f"   Oversampling: {fs_over} Hz ({sampling.classify_sampling(fs_over, signal_frequency)})")
    print(f"     → {len(t_over)} samples")

    # ========== 3. FREQUENCY ANALYSIS ==========
    print("\n[3] Computing frequency spectra...")

    freqs_continuous, mags_continuous = frequency_analysis.compute_fft(signal_continuous, sampling_rate_continuous)
    freqs_under, mags_under = frequency_analysis.compute_fft(signal_under, fs_under)
    freqs_nyquist, mags_nyquist = frequency_analysis.compute_fft(signal_nyquist, fs_nyquist)
    freqs_over, mags_over = frequency_analysis.compute_fft(signal_over, fs_over)

    # Find peaks
    peaks_under = frequency_analysis.get_frequency_peaks(freqs_under, mags_under, num_peaks=3)
    peaks_nyquist = frequency_analysis.get_frequency_peaks(freqs_nyquist, mags_nyquist, num_peaks=3)
    peaks_over = frequency_analysis.get_frequency_peaks(freqs_over, mags_over, num_peaks=3)

    print(f"   Original signal peak: {signal_frequency} Hz")
    print(f"   Undersampling peaks: {peaks_under[0]}")
    print(f"   At Nyquist peaks: {peaks_nyquist[0]}")
    print(f"   Oversampling peaks: {peaks_over[0]}")

    # ========== 4. VISUALIZATION ==========
    print("\n[4] Creating visualizations...")

    # Time domain comparison
    fig_time, axes_time = visualizations.plot_time_frequency_comparison(
        [
            (t_under, signal_under, freqs_under, mags_under, "Undersampling (8 Hz)"),
            (t_nyquist, signal_nyquist, freqs_nyquist, mags_nyquist, "At Nyquist (10 Hz)"),
            (t_over, signal_over, freqs_over, mags_over, "Oversampling (20 Hz)"),
        ],
        title=f"Sampling Theorem: {signal_frequency} Hz Signal",
        figsize=(16, 10)
    )

    # Save figure
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output', 'figures')
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(output_dir, "01_sampling_comparison.png")
    visualizations.save_figure(fig_time, output_file)

    # ========== 5. ALIASING ANALYSIS ==========
    print("\n[5] Aliasing Analysis:")

    aliasing_under = sampling.analyze_aliasing(signal_frequency, fs_under)
    print(f"\n   Undersampling (fs = {fs_under} Hz):")
    print(f"     - Is aliased: {aliasing_under['is_aliased']}")
    print(f"     - Original frequency: {aliasing_under['original_frequency']} Hz")
    print(f"     - Apparent frequency: {aliasing_under['aliased_frequency']:.2f} Hz")

    aliasing_over = sampling.analyze_aliasing(signal_frequency, fs_over)
    print(f"\n   Oversampling (fs = {fs_over} Hz):")
    print(f"     - Is aliased: {aliasing_over['is_aliased']}")
    print(f"     - Original frequency: {aliasing_over['original_frequency']} Hz")
    print(f"     - Apparent frequency: {aliasing_over['aliased_frequency']:.2f} Hz")

    # ========== 6. KEY INSIGHTS ==========
    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)

    print(f"\n1. Nyquist Theorem: To properly sample a {signal_frequency} Hz signal,")
    print(f"   we need a sampling rate of at least {nyquist_rate} Hz.")

    print(f"\n2. Undersampling Effects: At {fs_under} Hz (below Nyquist),")
    print(f"   the signal appears as {aliasing_under['aliased_frequency']:.1f} Hz (ALIASING).")

    print(f"\n3. Perfect Reconstruction: At {fs_nyquist} Hz and above,")
    print(f"   we can perfectly reconstruct the original signal.")

    print(f"\n4. Over-engineering: Oversampling at {fs_over} Hz provides")
    print(f"   extra margin for safety and filter design.")

    print("\n" + "=" * 70)
    print(f"Output saved to: {output_file}")
    print("=" * 70)

    plt.show()


if __name__ == "__main__":
    main()

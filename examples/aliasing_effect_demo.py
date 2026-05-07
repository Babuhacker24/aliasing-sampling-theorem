"""
Aliasing Effect Demonstration

This example focuses on visualizing how aliasing occurs when
sampling below the Nyquist rate.
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
import matplotlib.pyplot as plt
from src import signal_generator, sampling, frequency_analysis, visualizations


def main():
    """Demonstrate aliasing effects with multiple signals."""

    print("=" * 70)
    print("ALIASING EFFECT DEMONSTRATION")
    print("=" * 70)

    # ========== 1. COMPOSITE SIGNAL ==========
    print("\n[1] Creating a composite signal...")

    # Create a signal with multiple frequency components
    components = [
        (3.0, 1.0, 0),      # 3 Hz, amplitude 1.0
        (7.0, 0.8, 0),      # 7 Hz, amplitude 0.8
        (12.0, 0.6, 0),     # 12 Hz, amplitude 0.6 (will be aliased!)
    ]

    max_freq = max(f for f, _, _ in components)
    nyquist_rate = sampling.calculate_nyquist_rate(max_freq)

    t_continuous, signal_continuous = signal_generator.generate_composite_signal(
        components,
        duration=2.0,
        sampling_rate=1000
    )

    print(f"   Frequency components: {[f for f, _, _ in components]} Hz")
    print(f"   Maximum frequency: {max_freq} Hz")
    print(f"   Required Nyquist rate: {nyquist_rate} Hz")

    # ========== 2. SAMPLING AT DIFFERENT RATES ==========
    print("\n[2] Sampling scenarios...")

    # Adequate sampling
    fs_adequate = 25.0  # Above Nyquist
    t_adequate, signal_adequate = sampling.sample_signal(t_continuous, signal_continuous, fs_adequate)

    # Marginal sampling
    fs_marginal = 24.0  # Just below 2*12=24
    t_marginal, signal_marginal = sampling.sample_signal(t_continuous, signal_continuous, fs_marginal)

    # Severe undersampling
    fs_under = 10.0  # Well below Nyquist
    t_under, signal_under = sampling.sample_signal(t_continuous, signal_continuous, fs_under)

    scenarios = {
        'Adequate': (fs_adequate, t_adequate, signal_adequate),
        'Marginal': (fs_marginal, t_marginal, signal_marginal),
        'Undersampled': (fs_under, t_under, signal_under),
    }

    # ========== 3. FREQUENCY ANALYSIS ==========
    print("\n[3] Frequency domain analysis...")

    for scenario_name, (fs, t, signal) in scenarios.items():
        freqs, mags = frequency_analysis.compute_fft(signal, fs)
        peaks, _ = frequency_analysis.get_frequency_peaks(freqs, mags, num_peaks=5)

        nyquist = fs / 2
        is_nyquist_satisfied = sampling.is_nyquist_satisfied(fs, max_freq)

        print(f"\n   {scenario_name} (fs={fs} Hz, Nyquist={nyquist:.1f} Hz):")
        print(f"     - Satisfies Nyquist: {is_nyquist_satisfied}")
        print(f"     - Detected peaks: {peaks[:3]}")

        # Analyze each component
        for orig_freq in [3, 7, 12]:
            aliasing = sampling.analyze_aliasing(orig_freq, fs)
            if aliasing['is_aliased']:
                print(f"     - {orig_freq} Hz → appears as {aliasing['aliased_frequency']:.1f} Hz")

    # ========== 4. VISUALIZATION ==========
    print("\n[4] Creating visualizations...")

    # Compute spectra for visualization
    spectra_data = []
    for scenario_name, (fs, t, signal) in scenarios.items():
        freqs, mags = frequency_analysis.compute_fft(signal, fs)
        spectra_data.append((t, signal, freqs, mags, scenario_name))

    fig_comparison, axes = visualizations.plot_time_frequency_comparison(
        spectra_data,
        title="Aliasing Effects: Composite Signal (3 Hz + 7 Hz + 12 Hz)",
        figsize=(16, 10)
    )

    # Save figure
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output', 'figures')
    os.makedirs(output_dir, exist_ok=True)

    output_file = os.path.join(output_dir, "02_aliasing_effects.png")
    visualizations.save_figure(fig_comparison, output_file)

    # ========== 5. SPECIFIC ALIASING ANALYSIS ==========
    print("\n[5] Detailed Aliasing Analysis for Undersampling Case:")

    print(f"\n   Sampling Rate: {fs_under} Hz, Nyquist: {fs_under/2} Hz")
    print("   " + "-" * 50)

    for orig_freq in [3, 7, 12]:
        alias_info = sampling.analyze_aliasing(orig_freq, fs_under)
        status = "✓ NOT ALIASED" if not alias_info['is_aliased'] else "✗ ALIASED"
        print(f"   {orig_freq:2d} Hz → {alias_info['aliased_frequency']:5.1f} Hz  [{status}]")

    # ========== 6. FREQUENCY FOLDING DIAGRAM ==========
    print("\n[6] Creating frequency folding diagram...")

    fig_folding, ax = plt.subplots(figsize=(12, 6))

    # Plot frequency folding
    fs = fs_under
    nyquist = fs / 2

    # Original frequencies
    original_freqs = [3, 7, 12]
    colors = ['blue', 'green', 'red']

    for freq, color in zip(original_freqs, colors):
        ax.arrow(freq, 0, 0, 1.5, head_width=0.3, head_length=0.1, fc=color, ec=color, alpha=0.7)
        ax.text(freq, 1.7, f'{freq} Hz', ha='center', fontsize=10, color=color, fontweight='bold')

        # Show aliasing
        alias_info = sampling.analyze_aliasing(freq, fs)
        if alias_info['is_aliased']:
            alias_freq = alias_info['aliased_frequency']
            ax.arrow(alias_freq, -0.5, 0, -0.5, head_width=0.3, head_length=0.1,
                    fc=color, ec=color, alpha=0.7, linestyle='--')
            ax.text(alias_freq, -1.5, f'→ {alias_freq:.1f} Hz', ha='center', fontsize=10,
                   color=color, style='italic', fontweight='bold')

    # Mark important frequencies
    ax.axvline(0, color='black', linewidth=1)
    ax.axvline(nyquist, color='orange', linewidth=2, linestyle='--', label=f'Nyquist ({nyquist:.0f} Hz)')
    ax.axvspan(0, nyquist, alpha=0.1, color='green', label='Baseband')

    ax.set_xlim(-1, 15)
    ax.set_ylim(-2.5, 2.5)
    ax.set_xlabel('Frequency (Hz)', fontsize=12, fontweight='bold')
    ax.set_title(f'Frequency Folding (Sampling Rate = {fs} Hz)', fontsize=13, fontweight='bold')
    ax.legend(fontsize=11, loc='upper right')
    ax.grid(True, alpha=0.3)

    output_file_folding = os.path.join(output_dir, "02_frequency_folding.png")
    visualizations.save_figure(fig_folding, output_file_folding)

    # ========== 7. KEY INSIGHTS ==========
    print("\n" + "=" * 70)
    print("KEY INSIGHTS ABOUT ALIASING")
    print("=" * 70)

    print(f"\n1. CRITICAL FREQUENCY: The Nyquist frequency ({max_freq} Hz)")
    print("   is the highest frequency that can be properly sampled.")

    print(f"\n2. FREQUENCY FOLDING: Components above Nyquist fold back")
    print("   into the baseband as lower frequencies:")
    print("   - 12 Hz appears as 2 Hz (because 12 > Nyquist, folds to 10-12)")
    print("   - 15 Hz would appear as 5 Hz")
    print("   - 17 Hz would appear as 3 Hz")

    print(f"\n3. NO RECOVERY: Once aliased during sampling, the original")
    print("   frequency information is PERMANENTLY LOST.")

    print(f"\n4. PREVENTION: Use anti-aliasing filters BEFORE sampling")
    print("   to remove high-frequency components.")

    print("\n" + "=" * 70)
    print(f"Outputs saved to: {output_dir}")
    print("=" * 70)

    plt.show()


if __name__ == "__main__":
    main()

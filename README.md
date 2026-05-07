# Exploring Aliasing and the Sampling Theorem

A comprehensive Python project exploring the Nyquist-Shannon Sampling Theorem with interactive visualizations and animations.

## Project Overview

This project illustrates the effects of sampling and aliasing through:
- **Mathematical Theory**: Formal derivations of the Sampling Theorem
- **Signal Processing**: FFT analysis and frequency-domain visualization
- **Animations**: Interactive demonstrations of sampling, aliasing, and reconstruction
- **Real-World Applications**: Audio, imaging, and sensor data examples

## Features

✨ **Interactive Visualizations**
- Time-domain signal displays
- Frequency-domain analysis with FFT
- Side-by-side sampling rate comparisons
- Aliasing effect demonstrations

🎬 **Animations**
- Sampling process visualization
- Frequency wrapping animation (aliasing)
- Sinc interpolation reconstruction
- Interactive rate adjustment

🔊 **Real-World Examples**
- Audio sampling (CD quality, undersampling)
- Image aliasing (moiré patterns)
- Measurement system sampling

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/Babuhacker24/aliasing-sampling-theorem.git
cd aliasing-sampling-theorem

# Install dependencies
pip install -r requirements.txt
```

### Run Examples

```bash
# Basic sampling demonstration
python examples/basic_sampling_demo.py

# Aliasing effect visualization
python examples/aliasing_effect_demo.py

# Audio undersampling example
python examples/audio_example.py

# Interactive demo with slider controls
python examples/interactive_demo.py
```

## Project Structure

```
aliasing-sampling-theorem/
├── README.md                              # This file
├── requirements.txt                       # Python dependencies
├── .gitignore                             # Git ignore rules
│
├── docs/                                  # Documentation
│   ├── MATHEMATICAL_FOUNDATION.md         # Formal math derivations
│   ├── METHODOLOGY.md                     # Implementation approach
│   └── REAL_WORLD_APPLICATIONS.md         # Application examples
│
├── src/                                   # Core module implementations
│   ├── __init__.py
│   ├── signal_generator.py                # Signal generation utilities
│   ├── sampling.py                        # Sampling operations
│   ├── frequency_analysis.py              # FFT and frequency domain
│   ├── reconstruction.py                  # Signal reconstruction
│   ├── visualizations.py                  # Static plotting utilities
│   └── animations.py                      # Animation creation
│
├── examples/                              # Demonstration scripts
│   ├── basic_sampling_demo.py             # Simple sampling example
│   ├── aliasing_effect_demo.py            # Aliasing visualization
│   ├── audio_example.py                   # Real audio file example
│   ├── image_aliasing_demo.py             # Image aliasing effects
│   └── interactive_demo.py                # Interactive Plotly demo
│
├── data/                                  # Sample data files
│   └── sample_audio.wav                   # Example audio file
│
└── output/                                # Generated outputs
    ├── figures/                           # High-quality plots for report
    ├── animations/                        # Generated animation files
    └── audio/                             # Processed audio files
```

## Mathematical Concepts

### Sampling Theorem (Nyquist-Shannon)

A continuous-time signal can be perfectly reconstructed from its samples if the sampling frequency is at least twice the highest frequency component:

$$f_s \geq 2f_{max}$$

where $f_s$ is the sampling frequency and $f_{max}$ is the maximum frequency in the signal.

### Aliasing

When sampling below the Nyquist rate, high-frequency components are misrepresented as lower frequencies:

$$f_{alias} = |f_{signal} - k \cdot f_s|, \quad k \in \mathbb{Z}$$

## Key Results

This project demonstrates:
1. **Perfect Reconstruction**: Proper sampling enables exact signal recovery
2. **Aliasing Artifacts**: Undersampling creates false frequency components
3. **Sinc Interpolation**: Ideal reconstruction using sinc basis functions
4. **Practical Implications**: Real-world consequences of improper sampling

## Real-World Applications Covered

- 🎵 **Audio**: CD quality sampling (44.1 kHz), speech undersampling
- 📷 **Imaging**: Moiré patterns, camera sensor aliasing
- 📊 **Measurements**: Oscilloscope sampling, data acquisition systems
- 🏥 **Medical**: EEG/ECG monitoring, biomedical signal processing

## Dependencies

- `numpy`: Numerical computing
- `scipy`: Scientific computing and signal processing
- `matplotlib`: Static visualization and animations
- `plotly`: Interactive visualizations
- `soundfile`: Audio file I/O

See `requirements.txt` for complete list and versions.

## Usage Examples

### Basic Sampling Demonstration

```python
from src.signal_generator import generate_sine_wave
from src.sampling import sample_signal
from src.frequency_analysis import compute_fft
from src.visualizations import plot_time_frequency_comparison

# Generate a 5 Hz sine wave
t, signal = generate_sine_wave(frequency=5, duration=2)

# Sample at different rates
nyquist_rate = 2 * 5  # 10 Hz for 5 Hz signal
t_under, signal_under = sample_signal(t, signal, fs=8)   # Below Nyquist
t_at, signal_at = sample_signal(t, signal, fs=10)        # At Nyquist
t_over, signal_over = sample_signal(t, signal, fs=20)    # Above Nyquist

# Analyze frequency content
freqs_under, mag_under = compute_fft(signal_under, fs=8)
freqs_at, mag_at = compute_fft(signal_at, fs=10)
freqs_over, mag_over = compute_fft(signal_over, fs=20)

# Visualize
plot_time_frequency_comparison([
    (t_under, signal_under, freqs_under, mag_under, "8 Hz (Below Nyquist)"),
    (t_at, signal_at, freqs_at, mag_at, "10 Hz (At Nyquist)"),
    (t_over, signal_over, freqs_over, mag_over, "20 Hz (Above Nyquist)")
])
```

## Author

Blanca  
Approximation Course Project  
May 2026

## License

This project is provided for educational purposes.

## References

- Oppenheim, A. V., & Schafer, R. W. (2009). *Discrete-time signal processing*.
- Nyquist, H. (1928). Certain factors affecting telegraph speed. *Bell System Technical Journal*.
- Shannon, C. E. (1949). Communication in the presence of noise. *Proceedings of the IRE*.

---

**Last Updated**: May 2026  
**Repository**: https://github.com/Babuhacker24/aliasing-sampling-theorem

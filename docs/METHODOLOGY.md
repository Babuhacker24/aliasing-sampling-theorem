# Methodology: Implementation Approach

## Overview

This document describes the implementation strategy for the Aliasing and Sampling Theorem project, including architectural decisions, algorithm choices, and design patterns.

## 1. Project Architecture

### Modular Design

The project is organized into specialized modules, each handling a specific aspect of signal processing:

```
src/
├── signal_generator.py    - Signal creation and band-limiting
├── sampling.py            - Sampling operations and analysis
├── frequency_analysis.py  - FFT and frequency-domain tools
├── reconstruction.py      - Various interpolation methods
├── visualizations.py      - Static plotting utilities
└── animations.py          - Dynamic visualizations
```

**Benefits:**
- Each module has a single responsibility
- Easy to test and debug individual components
- Clear dependency flow
- Reusable across different examples

### Dependency Flow

```
Signal Generation
    ↓
Sampling
    ↓
Frequency Analysis ←─→ Reconstruction
    ↓
Visualization & Animation
```

## 2. Signal Generation Strategy

### Continuous Representation

Since Python works with discrete data, we represent "continuous" signals as high-resolution sampled signals:

```python
# Create "continuous" signal at 1000 Hz (dense sampling)
t_cont, x_cont = generate_sine_wave(freq=5, duration=2, sampling_rate=1000)
```

**Why 1000 Hz?**
- High enough to approximate continuous signals well
- Low enough for computational efficiency
- Standard for many signal processing applications

### Band-Limited Signals

The Sampling Theorem requires band-limited signals. We ensure this by:

1. **Explicit Limitation**: Only generate sine waves and simple Fourier series
2. **Harmonics Truncation**: For square/triangle waves, use finite harmonics (9th order)
3. **Documentation**: Clearly state the maximum frequency for each signal

Example:
```python
# Square wave with max frequency at 9*f (9th harmonic)
t, x = generate_square_wave(frequency=1, duration=2)
# Max frequency ≈ 9 Hz
```

## 3. Sampling Implementation

### Algorithm

The sampling process is straightforward:

1. Given: continuous signal x(t) and desired sampling rate fs
2. Calculate sampling period: Ts = 1/fs
3. Extract samples at times: t_n = n * Ts
4. Result: x[n] = x(n*Ts)

**Implementation:**
```python
def sample_signal(t_continuous, signal_continuous, sampling_rate):
    # Create new time vector at sampling rate
    duration = t_continuous[-1]
    t_sampled = np.arange(0, duration + 1/sampling_rate, 1/sampling_rate)
    
    # Interpolate signal at sample times
    signal_sampled = np.interp(t_sampled, t_continuous, signal_continuous)
    
    return t_sampled, signal_sampled
```

### Nyquist Analysis

We provide utilities to classify sampling:

```python
# Classification function
classify = sampling.classify_sampling(fs=8, max_freq=5)
# Returns: "undersampling" (because 8 < 10)
```

This helps students understand the relationship between actual and required sampling rates.

## 4. Frequency Analysis

### FFT Computation

We use `numpy.fft.fft()` for efficient computation:

```python
def compute_fft(signal, sampling_rate):
    N = len(signal)
    fft_vals = np.fft.fft(signal)
    freqs = np.fft.fftfreq(N, 1/sampling_rate)
    mags = np.abs(fft_vals) / N
    
    # Return only positive frequencies
    pos_idx = freqs >= 0
    return freqs[pos_idx], mags[pos_idx]
```

**Key Points:**
- Normalized magnitude by N for proper scaling
- Return only positive frequencies (by symmetry)
- Magnitude duplication for RMS interpretation

### Zero-Padding

We support zero-padding for better frequency resolution:

```python
freqs, mags = compute_fft(signal, fs, zero_pad=1000)
```

**Educational Value:**
- Shows relationship between time-domain length and frequency resolution
- Clarifies that padding doesn't prevent aliasing—only improves visualization

### Peak Detection

We find significant frequency peaks automatically:

```python
peaks, mags = get_frequency_peaks(freqs, magnitudes, num_peaks=5)
```

This helps identify aliased components automatically.

## 5. Reconstruction Methods

### Comparison of Methods

We implement four reconstruction approaches with increasing sophistication:

#### 1. Zero-Order Hold (Staircase)
- **Formula**: x̂(t) = x[n] for nTs ≤ t < (n+1)Ts
- **Quality**: Low (discontinuous)
- **Computation**: O(N)
- **Use**: Illustrate why naive reconstruction fails

#### 2. Linear Interpolation
- **Formula**: Linear fit between adjacent samples
- **Quality**: Medium (continuous but not smooth)
- **Computation**: O(N)
- **Use**: Common in practice, simple baseline

#### 3. Cubic Spline
- **Formula**: Cubic polynomials between samples
- **Quality**: Good (smooth, C² continuous)
- **Computation**: O(N)
- **Use**: Practical compromise

#### 4. Sinc Interpolation (Ideal)
- **Formula**: x̂(t) = Σ x[n] sinc((t - nTs)/Ts)
- **Quality**: Perfect (for band-limited signals)
- **Computation**: O(N²) (expensive!)
- **Use**: Theoretical ideal, educational

### Windowed Sinc (Practical)

For large signals, we use windowed sinc:

```python
def reconstruct_sinc_windowed(t_sampled, signal_sampled, t_cont, fs, window_support=10):
    # Only include sinc contributions within ±window_support samples
    # Apply Hann window for smooth truncation
```

**Trade-off**: Slightly lower quality but O(N) computation

### Error Metrics

We compute multiple error measures:

```python
errors = {
    'mse': mean squared error,
    'rmse': root mean squared error,
    'mae': mean absolute error,
    'max_error': maximum absolute error,
    'snr_db': signal-to-noise ratio in dB
}
```

This allows quantitative comparison of reconstruction methods.

## 6. Visualization Strategy

### Publication Quality

All plots are designed for report inclusion:

- **Resolution**: 300 DPI minimum
- **Colors**: Print-friendly, colorblind-safe
- **Labels**: Large, clear fonts (11-12 pt)
- **Grid**: Light alpha for readability
- **Legends**: Positioned intelligently

### Figure Types

#### Time Domain
```python
plot_time_domain(t, signal, "Title")
```
Shows signal waveform, useful for sampling visualization

#### Frequency Domain
```python
plot_frequency_domain(freqs, mags, "Magnitude Spectrum")
```
Shows which frequencies are present

#### Comparison Plots
```python
plot_time_frequency_comparison(scenarios)
```
Side-by-side time/frequency for easy comparison

#### Reconstruction
```python
plot_reconstruction_comparison(...)
```
Shows effectiveness of different methods

## 7. Animation Strategy

### Three Key Animations

#### 1. Sampling Animation
Shows how the continuous signal is captured:
- Smooth continuous curve
- Sample points appearing one-by-one
- Growing list of sampled values

#### 2. Reconstruction Animation
Shows sinc interpolation building the signal:
- Individual sinc basis functions
- Cumulative sum forming the signal
- Convergence visualization

#### 3. Aliasing Animation
Shows frequency folding as frequency sweeps:
- Signal waveform changing
- Frequency representation
- Apparent vs. actual frequency

### Animation Parameters

```python
create_sampling_animation(
    t_continuous, signal,
    sampling_rate=8,
    output_file="sampling.mp4",
    fps=30,      # Smooth motion
    duration=3   # Brief but complete
)
```

## 8. Testing & Verification

### Mathematical Verification

For proper sampling, we verify:
1. Nyquist condition: fs ≥ 2*f_max
2. Reconstruction quality: SNR should be high
3. Frequency accuracy: Peaks at expected locations

### Example Checks

```python
# Check 1: Nyquist satisfied
assert fs >= 2 * max_freq

# Check 2: Reconstruction SNR
errors = compute_reconstruction_error(original, reconstructed)
assert errors['snr_db'] > 30  # Good reconstruction

# Check 3: Frequency peaks
peaks, _ = get_frequency_peaks(freqs, mags, num_peaks=1)
assert np.abs(peaks[0] - original_freq) < 0.1
```

## 9. Performance Considerations

### Computational Complexity

| Operation | Complexity | Notes |
|-----------|-----------|-------|
| FFT | O(N log N) | Standard np.fft.fft |
| Ideal Sinc Reconstruction | O(N²) | Compute all sinc values |
| Windowed Sinc | O(N) | Limited window support |
| Zero-Order Hold | O(N) | Trivial |

### Memory Usage

For typical signals:
- 1000 Hz, 10 second duration → 10,000 samples
- Each sample: 8 bytes (float64)
- Total: ~80 KB (negligible)

### Optimization Notes

- Vectorized NumPy operations
- Limited loops in inner functions
- FFT is already optimized
- Animations pre-compute all frames

## 10. Educational Emphasis

### Key Learning Outcomes

1. **Mathematical Understanding**
   - Nyquist Theorem derivation
   - Frequency domain interpretation
   - Aliasing formula

2. **Practical Intuition**
   - What happens at different sampling rates?
   - Visual/auditory consequences
   - Real-world applications

3. **Implementation Skills**
   - FFT computation
   - Signal processing pipelines
   - Error measurement

4. **Visualization Mastery**
   - Time-frequency relationships
   - Frequency folding concepts
   - Reconstruction quality assessment

### Misconception Prevention

We explicitly address common mistakes:

```python
# Misconception: "Zero-padding prevents aliasing"
# Reality: Shows it doesn't
zero_pad = 10000
freqs, mags = compute_fft(undersampled_signal, fs, zero_pad)
# Still shows aliasing! (higher resolution, but same content)

# Misconception: "Any interpolation recovers the signal"
# Reality: Only ideal reconstruction works perfectly
# Show RMSE comparisons for evidence
```

---

**Last Updated**: May 2026  
**For Questions**: Refer to MATHEMATICAL_FOUNDATION.md for theory details.

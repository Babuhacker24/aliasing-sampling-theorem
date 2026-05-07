# Mathematical Foundation: Sampling Theorem and Aliasing

## 1. Introduction to Continuous and Discrete Signals

### 1.1 Continuous-Time Signals

A continuous-time signal $x(t)$ is defined for all real values of time $t \in \mathbb{R}$. Examples include:
- Analog audio waveforms
- Natural physical phenomena
- Mathematical functions like $\sin(2\pi ft)$

### 1.2 Discrete-Time Signals

A discrete-time signal $x[n]$ is defined only for integer values $n \in \mathbb{Z}$. It represents samples of a continuous signal:

$$x[n] = x(nT_s)$$

where $T_s = 1/f_s$ is the sampling period and $f_s$ is the sampling frequency (samples per second).

---

## 2. Frequency Domain Analysis

### 2.1 Fourier Transform

The continuous-time Fourier transform of $x(t)$ is:

$$X(f) = \int_{-\infty}^{\infty} x(t) e^{-j2\pi ft} \, dt$$

This transforms the signal from the time domain to the frequency domain, showing which frequencies are present in the signal.

### 2.2 Discrete-Time Fourier Transform (DTFT)

For a discrete signal $x[n]$, the DTFT is:

$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty} x[n] e^{-j\omega n}$$

where $\omega = 2\pi f / f_s$ is the normalized angular frequency.

### 2.3 Discrete Fourier Transform (DFT) and FFT

For practical computation with N samples, we use the DFT:

$$X[k] = \sum_{n=0}^{N-1} x[n] e^{-j2\pi kn/N}, \quad k = 0, 1, \ldots, N-1$$

The Fast Fourier Transform (FFT) computes this efficiently in $O(N \log N)$ time.

---

## 3. The Nyquist-Shannon Sampling Theorem

### 3.1 Statement

**Nyquist-Shannon Sampling Theorem**: A band-limited continuous signal with maximum frequency $f_{max}$ can be perfectly reconstructed from its samples if the sampling frequency satisfies:

$$f_s \geq 2 f_{max}$$

The minimum required sampling frequency is called the **Nyquist rate**:

$$f_{Nyquist} = 2 f_{max}$$

### 3.2 Mathematical Basis

The proof relies on the frequency-domain representation. When we sample a continuous signal:

$$x_s(t) = x(t) \cdot \delta_T(t) = \sum_{n=-\infty}^{\infty} x(nT_s) \delta(t - nT_s)$$

The Fourier transform of the sampled signal is:

$$X_s(f) = \frac{1}{T_s} \sum_{k=-\infty}^{\infty} X(f - kf_s)$$

This is a **periodic repetition** of the original spectrum, shifted by multiples of $f_s$.

### 3.3 Conditions for Perfect Reconstruction

1. **Band-Limited Signal**: The original signal must be band-limited: $X(f) = 0$ for $|f| > f_{max}$

2. **Adequate Sampling Rate**: $f_s > 2f_{max}$ (strictly greater than)

3. **Ideal Reconstruction Filter**: Use an ideal low-pass filter with cutoff at $f_s/2$

When these conditions are met, the original signal can be perfectly reconstructed:

$$x(t) = \sum_{n=-\infty}^{\infty} x[n] \text{sinc}\left(\frac{t - nT_s}{T_s}\right)$$

where the sinc function is defined as:

$$\text{sinc}(u) = \frac{\sin(\pi u)}{\pi u}$$

---

## 4. Aliasing: When Sampling Goes Wrong

### 4.1 Definition

**Aliasing** occurs when a continuous signal is sampled below the Nyquist rate, causing high-frequency components to be misrepresented as lower frequencies in the sampled signal.

### 4.2 Frequency Domain Explanation

When $f_s < 2f_{max}$, the periodic repetitions of the spectrum (from Equation 3.2) **overlap**:

$$X_s(f) = \frac{1}{T_s} \sum_{k=-\infty}^{\infty} X(f - kf_s)$$

This overlap causes frequency components to "fold" into the baseband $[-f_s/2, f_s/2]$.

### 4.3 Aliasing Frequency

For a sinusoid at frequency $f_0$ sampled at rate $f_s$, the aliased frequency is:

$$f_{alias} = f_0 - f_s \left\lfloor \frac{f_0 + f_s/2}{f_s} \right\rfloor$$

Or more intuitively, for any frequency $f_0$:

$$f_{alias} \in [-f_s/2, f_s/2]$$

For example, if $f_0 = 7$ kHz and $f_s = 10$ kHz:
- The signal appears at $f_{alias} = 7 - 10 = -3$ kHz, or $3$ kHz in magnitude

### 4.4 The Folding Phenomenon

Frequencies that exceed $f_s/2$ are "folded back" into the Nyquist band. This creates the classic aliasing artifact where high frequencies appear as low frequencies:

```
Original frequency: f
Sampled frequency:  (f mod fs) if (f mod fs) < fs/2
                    fs - (f mod fs) if (f mod fs) > fs/2
```

---

## 5. Signal Reconstruction

### 5.1 Ideal Reconstruction (Sinc Interpolation)

The ideal reconstruction formula uses the sinc function as the interpolation kernel:

$$\hat{x}(t) = \sum_{n=-\infty}^{\infty} x[n] \text{sinc}\left(\frac{t - nT_s}{T_s}\right)$$

Each sample value $x[n]$ is scaled by a sinc function centered at that sample time. The sinc functions:
- Equal 1 at their center ($u = 0$)
- Equal 0 at all other sample times ($u = n$ for integer $n \neq 0$)
- Decay as $1/u$ away from the center

### 5.2 Practical Reconstruction Methods

Since ideal sinc interpolation is computationally expensive and cannot use future samples, practical methods include:

1. **Zero-Order Hold (Staircase)**
   $$\hat{x}(t) = x[n] \quad \text{for } nT_s \leq t < (n+1)T_s$$
   - Simple but creates discontinuities
   - Introduces high-frequency artifacts

2. **Linear Interpolation**
   $$\hat{x}(t) = x[n] + (x[n+1] - x[n]) \frac{(t - nT_s)}{T_s}$$
   - Better than zero-order hold
   - Still has approximation error

3. **Higher-Order Splines**
   - Cubic splines, B-splines
   - Better smoothness properties
   - Still not as good as sinc interpolation

4. **Sinc Interpolation (Approximated)**
   - Use windowed sinc (Kaiser window, etc.)
   - Truncate to finite support
   - Best practical reconstruction

---

## 6. Connection Between Theory and Implementation

### 6.1 FFT and the Sampling Theorem

The DFT gives us samples of the Fourier transform at discrete frequencies:

$$f_k = \frac{k \cdot f_s}{N}, \quad k = 0, 1, \ldots, N-1$$

The frequency resolution is:

$$\Delta f = \frac{f_s}{N}$$

To properly resolve frequencies up to $f_{max}$, we need:
- $N$ large enough so that $\Delta f < f_{max}$
- $f_s > 2f_{max}$ (Nyquist condition)

### 6.2 Visualization of Aliasing in FFT

When undersampling occurs:
1. The FFT shows frequency components at incorrect locations
2. High-frequency components appear as low frequencies
3. The magnitude spectrum shows energy in unexpected places
4. No amount of FFT resolution can recover the true spectrum without proper sampling

### 6.3 Zero-Padding and FFT Resolution

Zero-padding increases frequency resolution without adding information:

$$X_{padded}[k] \text{ has higher } \Delta f \text{ resolution}$$

However, it does NOT prevent aliasing! The original sampling must be adequate.

---

## 7. Key Insights for the Project

1. **Sampling is Irreversible**: Once sampled below Nyquist, information is permanently lost
2. **Prevention is Key**: Use anti-aliasing filters BEFORE sampling (analog filter)
3. **Frequency Wrapping**: Understand that aliased signals are not random; they follow specific frequency folding patterns
4. **Real-World Trade-offs**:
   - Higher sampling rates → better fidelity, more data storage
   - Lower sampling rates → less storage, but risk of aliasing
   - Practical systems use oversampling with filtering

---

## 8. References

1. Oppenheim, A. V., & Schafer, R. W. (2009). *Discrete-time signal processing* (3rd ed.). Pearson.
2. Proakis, J. G., & Manolakis, D. G. (2007). *Digital signal processing* (4th ed.). Pearson.
3. Nyquist, H. (1928). Certain factors affecting telegraph speed. *Bell System Technical Journal*, 7(2), 324-346.
4. Shannon, C. E. (1949). Communication in the presence of noise. *Proceedings of the IRE*, 37(1), 10-21.

---

**Next**: See METHODOLOGY.md for implementation details and REAL_WORLD_APPLICATIONS.md for practical examples.

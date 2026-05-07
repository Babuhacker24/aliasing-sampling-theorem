# Getting Started with the Aliasing & Sampling Theorem Project

Welcome! This guide will help you get up and running quickly.

## Quick Setup (2 minutes)

### 1. Clone the Repository

```bash
git clone https://github.com/Babuhacker24/aliasing-sampling-theorem.git
cd aliasing-sampling-theorem
```

### 2. Create Virtual Environment (Optional but Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Your First Demo (1 minute)

```bash
# Basic sampling demonstration
python examples/basic_sampling_demo.py

# Aliasing effect visualization
python examples/aliasing_effect_demo.py
```

You'll see plots pop up showing:
- How different sampling rates affect signals
- Aliasing effects
- Frequency domain analysis

## Understanding the Project Structure

```
aliasing-sampling-theorem/
├── src/                          # Core modules
│   ├── signal_generator.py       # Create signals
│   ├── sampling.py               # Sample signals
│   ├── frequency_analysis.py     # FFT analysis
│   ├── reconstruction.py         # Reconstruct signals
│   ├── visualizations.py         # Create plots
│   └── animations.py             # Make animations
│
├── examples/                      # Demo scripts (START HERE!)
│   ├── basic_sampling_demo.py    # ← Run this first
│   ├── aliasing_effect_demo.py   # ← Then this
│   └── ...
│
├── docs/                          # Documentation
│   ├── MATHEMATICAL_FOUNDATION.md # Theory (deep dive)
│   └── METHODOLOGY.md             # How we implemented it
│
└── output/                        # Generated figures & animations
```

## Three Levels of Engagement

### 👶 **Level 1: Just Run It**
```bash
python examples/basic_sampling_demo.py
```
- See what aliasing looks like
- Understand Nyquist rate visually
- Takes 30 seconds

### 👨‍💼 **Level 2: Modify and Experiment**

Edit `examples/basic_sampling_demo.py`:
```python
# Try a different signal frequency
signal_frequency = 3.0  # Change from 5.0

# Try different sampling rates
fs_under = 5.0  # Even lower
fs_over = 30.0  # Much higher
```

Run it and see what changes!

### 🧠 **Level 3: Deep Understanding**

Read the documentation:
1. Start with `docs/MATHEMATICAL_FOUNDATION.md`
2. Understand the formulas
3. See how they're implemented in `src/`

Then implement your own signals and analyses.

## Common Tasks

### Q: How do I create a custom signal?

```python
from src import signal_generator

# Sine wave
t, x = signal_generator.generate_sine_wave(
    frequency=10,    # Hz
    duration=2,      # seconds
    sampling_rate=1000
)

# Composite (multiple frequencies)
t, x = signal_generator.generate_composite_signal(
    components=[(5, 1.0, 0), (15, 0.5, 0)],
    duration=2
)
```

### Q: How do I sample and analyze?

```python
from src import sampling, frequency_analysis

# Sample
t_samples, x_samples = sampling.sample_signal(
    t, x,
    sampling_rate=20  # Hz
)

# Analyze frequencies
freqs, mags = frequency_analysis.compute_fft(x_samples, 20)
```

### Q: How do I visualize?

```python
from src import visualizations

# Simple time plot
fig, ax = visualizations.plot_time_domain(t, x)

# Frequency plot
fig, ax = visualizations.plot_frequency_domain(freqs, mags)

# Save it
visualizations.save_figure(fig, "my_plot.png")
```

### Q: How do I compare reconstruction methods?

```python
from src import reconstruction

# Reconstruct using different methods
methods = reconstruction.compare_reconstruction_methods(
    t_samples, x_samples,
    t,  # Where to reconstruct
    x   # Original (for comparison)
)

# Check errors
for method, result in methods.items():
    print(f"{method}: SNR = {result['errors']['snr_db']:.1f} dB")
```

## Key Concepts to Understand

### 🎯 The Sampling Theorem
> If a signal contains no frequencies higher than f_max, 
> it can be perfectly reconstructed from samples taken at rate f_s ≥ 2*f_max

### 📊 Aliasing
> When f_s < 2*f_max, high frequencies appear as LOW frequencies

Example: A 12 Hz signal sampled at 10 Hz appears as 2 Hz (fake!)

### 📈 Nyquist Rate
> The minimum sampling rate = 2 × maximum signal frequency

For a 5 Hz signal → Nyquist rate = 10 Hz

## Making Animations

```bash
# Basic sampling animation
python examples/create_sampling_animation.py

# Reconstruction animation
python examples/create_reconstruction_animation.py

# Aliasing animation  
python examples/create_aliasing_animation.py
```

These create `.mp4` files you can include in reports or presentations.

## Troubleshooting

### Q: "No module named 'src'"

Make sure you're in the project root directory:
```bash
cd aliasing-sampling-theorem
python examples/basic_sampling_demo.py
```

### Q: "Import error: No module named 'numpy'"

Install dependencies:
```bash
pip install -r requirements.txt
```

### Q: Plots aren't showing up

Add this at the end of your script:
```python
import matplotlib.pyplot as plt
plt.show()
```

## Next Steps

1. ✅ Run `examples/basic_sampling_demo.py`
2. ✅ Run `examples/aliasing_effect_demo.py`
3. ✅ Read `docs/MATHEMATICAL_FOUNDATION.md`
4. ✅ Modify an example to test your understanding
5. ✅ Create your own demonstration

## Getting Help

- **Theory questions?** → Read `docs/MATHEMATICAL_FOUNDATION.md`
- **Implementation questions?** → Check `docs/METHODOLOGY.md`
- **Code examples?** → See `examples/` directory
- **API reference?** → Check function docstrings in `src/`

## Contributing

Have an idea for a better explanation or visualization?
- Create a new example in `examples/`
- Update documentation
- Add new signal types to `signal_generator.py`
- Commit and push to your GitHub fork!

---

**Happy Learning!** 🚀

For more detailed information, see:
- `README.md` - Project overview
- `docs/MATHEMATICAL_FOUNDATION.md` - Theory
- `docs/METHODOLOGY.md` - Implementation details

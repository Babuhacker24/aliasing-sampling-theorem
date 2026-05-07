"""
Aliasing and Sampling Theorem Analysis Package

Core modules for signal processing, visualization, and animation.
"""

__version__ = "1.0.0"
__author__ = "Blanca"

from . import signal_generator
from . import sampling
from . import frequency_analysis
from . import reconstruction
from . import visualizations
from . import animations

__all__ = [
    'signal_generator',
    'sampling',
    'frequency_analysis',
    'reconstruction',
    'visualizations',
    'animations',
]

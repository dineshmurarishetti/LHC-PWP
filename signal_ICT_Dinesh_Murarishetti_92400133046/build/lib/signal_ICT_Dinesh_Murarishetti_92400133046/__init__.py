# __init__.py
"""Signal Generation and Operations package.

Modules:
    - unitary_signals: unit step, unit impulse, ramp
    - trigonometric_signals: sine, cosine, exponential
    - operations: time shift, time scale, addition, multiplication
"""
from . import unitary_signals
from . import trigonometric_signals
from . import operations

__all__ = ["unitary_signals", "trigonometric_signals", "operations"]

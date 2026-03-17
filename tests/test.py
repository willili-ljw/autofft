import numpy as np
from autofft import gaussian

def test_gaussian_peak():
    val = gaussian(0, amplitude=2, mean=0, sigma=1)
    assert np.isclose(val, 2)

def test_gaussian_symmetry():
    assert np.isclose(
        gaussian(1, mean=0),
        gaussian(-1, mean=0)
    )
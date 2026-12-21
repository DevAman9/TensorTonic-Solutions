import numpy as np

def row_extremes(data: list) -> np.ndarray:
    """
    Returns float64 rows of maxima, maximum indices, minima, and minimum indices.
    """
    a = np.array(data, dtype=np.float64)
    max = np.max(a, axis=1)
    min = np.min(a, axis=1)
    amax = np.argmax(a, axis=1)
    amin = np.argmin(a, axis=1)
    return np.stack([max, amax, min, amin], axis=0)

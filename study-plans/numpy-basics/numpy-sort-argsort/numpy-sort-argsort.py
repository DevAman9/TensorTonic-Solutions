import numpy as np

def sort_with_indices(data: list, axis: int) -> np.ndarray:
    """
    Returns a (2, m, n) float64 array of sorted values and source indices.
    """
    x = np.array(data, dtype=np.float64)
    sorted = np.sort(x, axis=axis) 
    indices = np.argsort(x, axis=axis)
    return np.stack((sorted, indices), axis=0)

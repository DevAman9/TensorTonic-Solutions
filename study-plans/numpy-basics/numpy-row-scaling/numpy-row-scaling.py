import numpy as np

def scale_rows(data: list, weights: list) -> np.ndarray:
    """
    Returns a float64 matrix with each row multiplied by its weight.
    """
    x = np.array(data, dtype=np.float64)
    y = np.array(weights, dtype=np.float64)
    return np.multiply(x, y[:, np.newaxis])

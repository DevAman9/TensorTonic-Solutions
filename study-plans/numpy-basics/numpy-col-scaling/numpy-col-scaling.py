import numpy as np

def scale_cols(data: list, weights: list) -> np.ndarray:
    """
    Returns a float64 matrix with each column multiplied by its weight.
    """
    x = np.array(data, dtype=np.float64)
    y = np.array(weights, dtype=np.float64)
    # result = np.matmul(x, y[np.newaxis, :])
    return np.multiply(x, y)
    # return x

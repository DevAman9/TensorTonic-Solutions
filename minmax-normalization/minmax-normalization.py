import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    x = np.array(X, dtype=np.float64)
    maximum = np.max(x, axis= axis, keepdims=True)
    minimum = np.min(x, axis=axis, keepdims=True)
    data_range = maximum - minimum
    saferange = np.where(data_range > eps, data_range, 1.0)
    return (x- minimum) / saferange
import numpy as np

def summarize(data: list, axis: int) -> np.ndarray:
    """
    Returns float64 rows of mean, standard deviation, minimum, and maximum.
    """
    x = np.array(data, dtype=np.float64)
    mean = np.mean(x, axis=axis)
    std = np.std(x, axis=axis)
    min = np.min(x, axis=axis)
    max = np.max(x, axis=axis)
    return np.vstack((mean, std, min, max))

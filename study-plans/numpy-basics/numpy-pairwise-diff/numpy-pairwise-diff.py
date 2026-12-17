import numpy as np

def pairwise_diff(a: list) -> np.ndarray:
    """
    Returns an (n, n) float64 array of signed pairwise differences.
    """
    x = np.array(a, dtype=np.float64)

    ## never thought the answer would be this simple
    subs = np.subtract(x[:, np.newaxis], x[np.newaxis, :])
    return subs

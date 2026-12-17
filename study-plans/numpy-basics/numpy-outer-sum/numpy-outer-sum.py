import numpy as np

def outer_sum(a: list, b: list) -> np.ndarray:
    """
    Returns an (m, n) float64 array of pairwise sums.
    """
    ## i couldnt figure this out until i saw the arrays were not numpy arrays but python lists
    x = np.array(a, dtype=np.float64)
    y = np.array(b, dtype=np.float64)
    add = x[: , np.newaxis] + y
    return add

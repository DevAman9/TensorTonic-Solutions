import numpy as np

def select_by_index(arr: list, indices: list, axis: int) -> np.ndarray:
    """
    Returns a 2D float64 array of the selected rows or columns.
    """
    x = np.array(arr, dtype=np.float64)
    ind = np.array(indices, dtype=int)
    res = np.take(x, ind, axis=axis)
    return res
    

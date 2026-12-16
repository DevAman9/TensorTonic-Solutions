import numpy as np

def extract_subarray(arr: list, row_start: int, row_stop: int, col_start: int, col_stop: int) -> np.ndarray:
    """
    Returns the selected 2D subarray with dtype float64.
    """
    arr = np.array(arr)
    C = np.asarray(arr[row_start:row_stop, col_start:col_stop], dtype=np.float64)
    return C

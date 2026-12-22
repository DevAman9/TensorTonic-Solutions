import numpy as np

def tile_diff(data: list, reps: int) -> np.ndarray:
    """
    Returns float64 slices of tiled values and next-row differences with a final zero row.
    """
    x=np.array(data, dtype=np.float64)
    repeat=np.tile(x, (reps, 1))

    diff = np.diff(repeat, axis=0)
    padded_arr = np.pad(diff, ((0, 1), (0, 0)))
    return np.stack([repeat, padded_arr])
    

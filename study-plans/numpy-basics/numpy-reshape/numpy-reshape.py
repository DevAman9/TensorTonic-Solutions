import numpy as np

def reshape_array(data: list, operation: str) -> np.ndarray:
    """
    Returns a float64 array with the shape selected by operation.
    """
    x = np.array(data, dtype= np.float64)
    if operation == "flatten": 
        return x.flatten()
    elif operation == "transpose": 
        return x.T
    elif operation == "add_batch": 
        return np.expand_dims(x, axis=0)

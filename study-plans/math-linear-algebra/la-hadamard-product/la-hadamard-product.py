import numpy as np

def hadamard_product(A: list, B: list) -> np.ndarray:
    """
    Returns the element-wise product as a float64 array.
    """ 
    C = np.array(np.multiply(A, B), dtype=np.float64)
    return C 
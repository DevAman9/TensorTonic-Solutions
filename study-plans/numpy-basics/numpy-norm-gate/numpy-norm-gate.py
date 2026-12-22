import numpy as np

def norm_gate(X: list, W: list, threshold: float) -> np.ndarray:
    """
    Returns an (n, k) float64 matrix of norm-gated transformed rows.
    """
    x = np.array(X, dtype=np.float64)
    w = np.array(W, dtype=np.float64)
    z = np.dot(x, w)
    square = np.linalg.norm(z, axis=1, keepdims=True)
    
    
    return np.where(square >= threshold, z, 0)

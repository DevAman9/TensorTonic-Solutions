import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    X = np.array(X, dtype=np.float64)
    std = (X.std(axis=axis , keepdims=True))
    np.where(std > eps, std, 1.0)
    XNormed = (X - X.mean(axis=axis, keepdims=True))/np.where(std > eps, std, 1.0)
    
    return XNormed
    
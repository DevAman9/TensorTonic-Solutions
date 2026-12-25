import numpy as np

def hessian_convexity_analysis(X: list, y: list) -> dict:
    """
    Returns the half-MSE Hessian, eigenvalues, and convexity.
    """
    x = np.array(X, dtype=np.float64)
    transpose = x.T
    # h = np.divide(transpose @ x, len(y))
    h = (transpose @ x) / x.shape[0]
    eig = np.linalg.eigvalsh(h)
    print(eig)
    d = h.shape[1]
    eps = np.finfo(np.float64).eps
    s = np.max(np.abs(eig))
    tau = max(1e-10, d * eps * s)
    is_convex = bool(np.all(eig >= -tau))
    return {"hessian": h, "eigenvalues": eig, "is_convex": is_convex}
    # print(h)
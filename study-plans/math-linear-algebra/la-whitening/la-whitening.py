import numpy as np

def whiten(X: list) -> np.ndarray:
    """
    Returns the whitened samples as a float64 array.
    """
    x = np.array(X, dtype=np.float64)
    mean = np.mean(x, axis=0)
    xc= x - mean
    cov = (xc.T @ xc) /(xc.shape[0] - 1)
    print(cov.shape) # finally it prints a square matrix. 
    eig, v = np.linalg.eigh(cov)
    v = v[:, ::-1]
    eig = eig[::-1]
    scale = np.where(eig > 1e-10, eig ** -0.5, 0.0)
    for j in range(0, v.shape[1]):
        idx = np.argmax(np.abs(v[:, j]))
        if (v[idx, j] < 0): 
            v[:, j] = v[:, j] * -1
    white = xc @ v * scale
    # finally solved it. damn took me a solid 84 minutes to figure this out. 
    return white
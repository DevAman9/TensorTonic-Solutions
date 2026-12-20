import numpy as np

def softmax_stability_analysis(z: list) -> dict:
    """
    Returns direct and stable softmax results with an issue flag.
    """
    x = np.array(z, dtype=np.float64)
    max = np.max(z)
    exp = np.exp(z)
    naive_sum = np.sum(exp)
    naive = np.divide(exp, naive_sum)
    stable_num = np.exp(np.subtract(z, max))
    stable_sum = np.sum(stable_num)
    stable = np.divide(stable_num, stable_sum)
    issues = (abs(np.sum(naive) - 1) > 1e-6) or not np.all(np.isfinite(naive))
    dicts = {"naive": naive, "stable": stable, "naive_has_issues": issues}
    return dicts
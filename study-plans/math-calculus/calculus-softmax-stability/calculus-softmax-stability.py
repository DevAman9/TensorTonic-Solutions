import numpy as np

def softmax_stability_analysis(z: list) -> dict:
    """
    Returns direct and stable softmax results with an issue flag.
    """
    x = np.array(z, dtype=np.float64)
    max = np.max(z)
    naive_num = np.exp(z)
    stable_num = np.exp(z-max)
    naive_sum = np.sum(naive_num)
    stable_sum = np.sum(stable_num)
    naive = naive_num/naive_sum
    stable = stable_num/stable_sum
    issues = False
    if not (np.isfinite(naive)).all() or (1 - np.sum(naive)) > 0.000001: 
        issues = True
    return {"naive": naive, "stable": stable, "naive_has_issues": issues}
    
    
    
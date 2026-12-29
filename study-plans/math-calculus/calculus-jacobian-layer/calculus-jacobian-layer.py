import numpy as np

def jacobian_network_layer(W: list, b: list, x: list) -> dict:
    """
    Returns layer values and analytical and numerical Jacobians.
    """
    w, b, x = np.array(W, dtype=np.float64), np.array(b, dtype=np.float64), np.array(x, dtype=np.float64)
    weights = (w*x[np.newaxis, :])
    bias = b[:]
    z = (np.sum(weights, axis=1)) + bias
    sigmoid = 1/(1+np.exp(-(z)))
    
    analytical_z = sigmoid*(1-sigmoid)
    analytical_final = analytical_z[:, np.newaxis] * w
    
    numerical = np.zeros_like(w)
    
    for j in range(len(x)): 
        added_x = x.copy()
        sub_x = x.copy()
        added_x[j] += 0.00001
        sub_x[j] -= 0.00001
        add_z = (np.sum((w*added_x[np.newaxis, :]), axis=1)) + bias
        add_sigmoid = 1/(1+np.exp(-(add_z)))
        sub_z = (np.sum((w*sub_x[np.newaxis, :]), axis=1)) + bias
        sub_sigmoid = 1/(1+np.exp(-(sub_z)))
        central = (add_sigmoid - sub_sigmoid)/(2*0.00001)
        print(numerical)
        numerical[:, j] = central
        print(numerical)
   
    return {"z": z, "f": sigmoid, "analytical_jacobian": analytical_final, "numerical_jacobian": numerical}
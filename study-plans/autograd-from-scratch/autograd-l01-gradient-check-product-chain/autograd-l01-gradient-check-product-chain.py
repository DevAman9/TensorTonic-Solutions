import numpy as np

def gradient_check_product_chain(
    a: float,
    b: float,
    c: float,
    f: float,
    h: float,
) -> tuple[float, list, list, float]:
    """
    Returns loss, analytic gradients, numerical gradients, and maximum error.
    """
    e = (a*b) + c
    loss = e * f
    ag = np.array([b*f, a*f, f, e])
    num_a = (((a+h) * b + c)*f - loss) / h
    num_b = (((a) * (b+h) + c)*f - loss) / h
    num_c = (((a) * (b) + (c+h))*f - loss) / h
    num_f = (((a) * (b) + (c))*(f+h) - loss) / h
    # we dont have to recompute the derived values after getting the numerical gradients. 
    ng = np.array([num_a, num_b, num_c, num_f])
    diff = np.subtract(ag, ng)
    print(f"The ag array is : {ag}", f"The ng array is : {ng}")
    return (loss, ag, ag, np.max(np.abs(diff)))
    
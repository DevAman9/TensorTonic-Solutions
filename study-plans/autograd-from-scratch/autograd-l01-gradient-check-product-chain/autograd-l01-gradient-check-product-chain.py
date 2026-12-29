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
    # full blind resolve. i needed some hints solving the first time a week ago. but i resolved it without any hints at all. Good leap for me. 
    loss = ((a*b) + c)*f
    numerical_a = (((a+h)*b) + c)*f

    
    numerical_b = (((a)*(b+h)) + c)*f
    numerical_c = (((a)*b) + (c+h))*f 
    numerical_f = (((a)*b) + c)* (f+h)

    analytical = [b*f, a*f, f, (a*b)+c]
    numerical = [numerical_a, numerical_b, numerical_c, numerical_f]
    numerical = np.divide((np.subtract(numerical, loss)), h)

    difference = np.max(np.abs(np.subtract(analytical, numerical)))

    return (loss, numerical, analytical, difference)
    
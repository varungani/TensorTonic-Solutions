import numpy as np
import math
def sample_var_std(x):
    """
    Compute sample variance and standard deviation.
    """
    # Write code here

    x=np.asarray(x)

    if x.size<2:
        raise ValueError("Sample size must be at least 2")

    variance = np.var(x, ddof=1)
    std_dev = np.std(x, ddof=1)

    return variance, std_dev
    pass
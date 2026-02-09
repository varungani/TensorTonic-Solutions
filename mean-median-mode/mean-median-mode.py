import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    # Write code here
    x=np.asarray(x)
    mean_x=np.mean(x)
    median_x=np.median(x)
    values, counts = np.unique(x, return_counts=True)
    max_count = np.max(counts)
    return mean_x,median_x,values[counts == max_count]

    pass
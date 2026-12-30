from collections import Counter
import numpy as np
import statistics as st
from scipy import stats

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = st.mean(x)
    median = st.median(x)
    # mode = st.mode(x)

    # # Mode
    # counts = {i: x.count(i) for i in set(x)}
    # max_count = max(counts.values())
    # mode = [k for k, v in counts.items() if v == max_count]

    mode = stats.mode(x, keepdims=True).mode[0]
        
    res= {"mean": float(mean) , "median": float(median), "mode": mode}

    return res
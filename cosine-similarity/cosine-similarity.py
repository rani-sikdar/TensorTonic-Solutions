import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    if all(x==0 for x in a) or all(x==0 for x in b):
        return float(0)
    else:
        cosine_sim = np.dot(a,b) / ( np.linalg.norm(a) * np.linalg.norm(b) )
    return float(cosine_sim)
        
    
    
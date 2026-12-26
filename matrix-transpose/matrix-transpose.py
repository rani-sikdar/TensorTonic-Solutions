import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    rows = len(A)
    cols = len(A[0])

    # initialize transpose
    transposed = [[0]* rows for _ in range(cols)]

    for i in range(rows):
        for j in range(cols):
            transposed[j][i] = A[i][j]
            
    return transposed

    

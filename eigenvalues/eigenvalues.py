import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    eigenvalues = np.linalg.eigvals(matrix)
    real_eigenvalues = np.real(eigenvalues).astype(float)

    return np.sort(real_eigenvalues)
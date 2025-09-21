import numpy as np

def generate_data(n_points):
    """
    Generates a 2D dataset of N random points where X and Y are
    independent random values between 0 and 1.

    Args:
        n_points (int): The number of data points to generate.

    Returns:
        A numpy array of shape (n_points, 2) containing the [x, y] coordinates.
    """
    # Generate n_points * 2 random numbers in a single call for efficiency
    data = np.random.rand(n_points, 2)
    return data
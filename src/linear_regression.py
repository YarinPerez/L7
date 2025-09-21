import numpy as np

def _calculate_mse(data, slope, intercept):
    """Calculates the Mean Squared Error for a given line and dataset."""
    x = data[:, 0]
    y = data[:, 1]
    y_predicted = slope * x + intercept
    error = np.mean((y - y_predicted) ** 2)
    return error

def find_best_fit(data, k_iterations):
    """
    Finds the best-fit line for a dataset using a Monte Carlo simulation.

    Args:
        data (np.array): The dataset of [x, y] points.
        k_iterations (int): The number of random lines to test.

    Returns:
        A tuple containing the (slope, intercept) of the best-fit line found.
    """
    min_error = float('inf')
    best_slope = 0
    best_intercept = 0

    # Define the search space for random lines. These ranges can be tuned.
    slope_range = (-10, 10)
    intercept_range = (-5, 5)

    print(f"Running simulation for {k_iterations} iterations...")

    for i in range(k_iterations):
        # Randomly generate a candidate line
        slope = np.random.uniform(slope_range[0], slope_range[1])
        intercept = np.random.uniform(intercept_range[0], intercept_range[1])

        # Calculate the error for this line
        error = _calculate_mse(data, slope, intercept)

        # If this line is the best one found so far, save it
        if error < min_error:
            min_error = error
            best_slope = slope
            best_intercept = intercept
            print(f"  -> New best fit found (Iteration {i+1}): MSE = {min_error:.4f}")

    print("\nSimulation complete.")
    return best_slope, best_intercept

import matplotlib.pyplot as plt
import numpy as np

def visualize_results(data, slope, intercept):
    """
    Visualizes the dataset and the best-fit line on a scatter plot.

    Args:
        data (np.array): The dataset of [x, y] points.
        slope (float): The slope of the best-fit line.
        intercept (float): The intercept of the best-fit line.
    """
    x = data[:, 0]
    y = data[:, 1]

    # Create the scatter plot of the data points
    plt.scatter(x, y, label='Data Points', alpha=0.6)

    # Create the points for the best-fit line
    x_line = np.linspace(min(x), max(x), 100)
    y_line = slope * x_line + intercept

    # Draw the best-fit line
    plt.plot(x_line, y_line, color='red', linewidth=2, label='Best-Fit Line')

    # Add titles and labels for clarity
    plt.title('2D Linear Regression via Monte Carlo')
    plt.xlabel('X Value')
    plt.ylabel('Y Value')
    plt.legend()
    plt.grid(True)

    # Display the plot
    print("Displaying results plot...")
    plt.show()

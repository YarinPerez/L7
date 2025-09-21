from user_input import get_user_input
from data_generator import generate_data
from linear_regression import find_best_fit
from visualization import visualize_results

def main():
    """Main function to run the linear regression program."""
    # Get parameters from the user
    n_points, k_iterations = get_user_input()

    # Generate the dataset
    dataset = generate_data(n_points)

    # Print the dataset to the console
    print("\n--- Generated Dataset ---")
    print(dataset)
    print("-------------------------\n")

    # Find the best-fit line using the simulation
    slope, intercept = find_best_fit(dataset, k_iterations)

    print(f"\n--- Results ---")
    print(f"Best Fit Line: y = {slope:.4f}x + {intercept:.4f}")
    print("---------------")

    # Visualize the results
    visualize_results(dataset, slope, intercept)


if __name__ == "__main__":
    main()


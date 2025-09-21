def get_positive_integer(prompt):
    """Prompts the user for a positive integer and handles invalid input."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_user_input():
    """
    Gets the number of data points (N) and iterations (K) from the user.

    Returns:
        A tuple containing (number_of_points, number_of_iterations).
    """
    print("--- Configuration ---")
    number_of_points = get_positive_integer("Enter the number of data points to generate (N): ")
    number_of_iterations = get_positive_integer("Enter the number of simulation iterations (K): ")
    print("--------------------\n")
    return number_of_points, number_of_iterations

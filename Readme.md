# 2D Linear Regression Visualizer

This program demonstrates a simple linear regression solution using a Monte Carlo method. It generates a 2D dataset of random points based on user input and then simulates a user-defined number of random lines to find the one that best fits the data. The program visualizes the data points and the resulting best-fit line.

## Features

*   Interactive CLI for user input (number of data points and simulation iterations).
*   Generates a 2D dataset of random, uncorrelated points where X and Y are independent values between 0 and 1.
*   Uses a Monte Carlo simulation to find the line of best fit.
*   Displays the generated dataset in the console.
*   Visualizes the dataset and the best-fit line using Matplotlib.

## Requirements

*   Python 3.x
*   NumPy
*   Matplotlib

## Installation

To install the required libraries, run the following command:

```bash
pip install numpy matplotlib
```

## Usage

To run the program, navigate to the project's root directory and execute the main script:

```bash
python src/main.py
```

The program will then prompt you to enter the number of data points and simulation iterations.

## Project Structure

```
.
├── src/
│   ├── main.py               # Main script to run the program
│   ├── user_input.py         # Handles user input
│   ├── data_generator.py     # Generates the 2D dataset
│   ├── linear_regression.py  # Core Monte Carlo simulation logic
│   └── visualization.py      # Handles plotting the results
├── docs/
│   ├── prd.md                # Product Requirements Document
│   ├── tasks.md              # Development tasks
│   └── tasks.json            # Tasks in JSON format
└── Readme.md
```

import numpy as np

# Parameters
num_families = 585
total_population = 3220

# Define the custom probability distribution for family sizes
family_sizes = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 22]
probabilities = [
    0.1,
    0.15,
    0.1,
    0.2,
    0.2,
    0.1,
    0.05,
    0.03,
    0.02,
    0.02,
    0.01,
    0.005,
    0.005,
    0.005,
]

# Generate family sizes based on the custom distribution
data = np.random.choice(family_sizes, size=num_families, p=probabilities)

# Adjust the total population to match the desired sum
current_sum = np.sum(data)
scaling_factor = total_population / current_sum
data = np.round(data * scaling_factor).astype(int)

# Ensure the sum is exactly 3220 by adjusting the last element
data[-1] += total_population - np.sum(data)

# Print the data points in a single column format
for value in data:
    print(f"{value:.2f}")

# Report the minimum and maximum values
print("\nMinimum value:", np.min(data))
print("Maximum value:", np.max(data))

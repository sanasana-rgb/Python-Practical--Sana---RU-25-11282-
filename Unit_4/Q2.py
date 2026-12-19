import numpy as np

# Generate 120 random values
arr = np.random.randint(10, 100, 120)

# Reshape into 30 days and 4 stores
data = arr.reshape(30, 4)

print("30 Days Data:\n", data)

# Weekly view
weekly = data.reshape(3, 10, 4)
print("Weekly Data:\n", weekly)

# Row-wise and column-wise statistics
print("Daily Sum:", np.sum(data, axis=1))
print("Store Average:", np.mean(data, axis=0))
print("Standard Deviation:", np.std(data, axis=0))
print("Highest Store:", np.argmax(np.sum(data, axis=0)))

# Extract first week and first store
print("First Week:\n", weekly[0])
print("First Store:", data[:, 0])

# Find values above 90th percentile
limit = np.percentile(data, 90)
print("Outliers:", data[data > limit])

# Broadcasting: calculate 10% tax
tax = data * 0.10
print("Tax Values:\n", tax)

# Replace invalid values using median
data = data.astype(float)
data[0, 0] = np.nan
median = np.nanmedian(data)
data = np.nan_to_num(data, nan=median)

print("After Replacing Missing Value:\n", data)

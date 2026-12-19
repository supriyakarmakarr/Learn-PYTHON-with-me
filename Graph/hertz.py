import numpy as np
import matplotlib.pyplot as plt

# Y-axis data
y = np.array([
    0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01,
    0.03, 0.10, 0.24, 0.38, 0.48, 0.58, 0.62, 0.60, 0.54, 0.45,
    0.36, 0.31, 0.32, 0.41, 0.61, 0.83, 1.02, 1.12, 1.12, 1.00,
    0.81, 0.68, 0.88, 1.21, 1.50, 1.75, 1.87, 1.88, 1.77, 1.56,
    1.32, 1.12, 0.98, 1.00, 1.15, 1.40, 1.65, 1.77, 1.54, 1.60,
    2.05, 1.95, 1.80, 1.63, 1.44, 1.48, 1.59, 1.75, 1.92, 2.11,
    2.26, 2.35, 2.36, 2.33, 2.25, 2.15, 2.06, 2.03, 2.05, 2.11,
    2.23, 2.38, 2.52, 2.64, 2.72, 2.57
])

# X-axis
x = np.arange(1, len(y) + 1)

# Smooth curve using NumPy interpolation
x_smooth = np.linspace(x.min(), x.max(), 1000)
y_smooth = np.interp(x_smooth, x, y)

# Plot data points
plt.scatter(x, y, s=20, label="Data Points")

# Plot smooth line
plt.plot(x_smooth, y_smooth, linewidth=2, label="Smooth Curve")

plt.xlabel("Voltage (V)")
plt.ylabel("Current")
plt.title("Franck-Hertz Curve")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()
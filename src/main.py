import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y = 2 * x + 3 + np.random.randn(100)
coeffs = np.polyfit(x, y, 1)
y_pred = coeffs[0] * x + coeffs[1]

plt.scatter(x, y, label="Data")
plt.plot(x, y_pred, color="red", label="Fit")
plt.legend()
plt.show()

print(f"Slope: {coeffs[0]:.2f}, Intercept: {coeffs[1]:.2f}")

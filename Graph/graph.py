import matplotlib.pyplot as plt
import numpy as np

x = np.array([4.72, 5.26, 5.55, 6.00, 6.52])  
y = np.array([0.32, 0.56, 0.69, 0.88, 1.07])   

m, c = np.polyfit(x, y, 1)

x_line = np.linspace(min(x), max(x), 100)
y_line = m * x_line + c

plt.scatter(x, y, color='blue', label='Data Points')

plt.plot(x_line, y_line,
         color='red',
         label=f'Slope = {m:.3f}')

# Show slope value on graph
plt.text(5.3, 0.8, f'm = {m:.3f}',
         fontsize=12,
         bbox=dict(facecolor='white'))

plt.xlabel("Frequancy")                 
plt.ylabel("Stopping Voltage (V)") 
plt.title("Graph with Slope")
plt.grid(True)
plt.legend()

print("Slope =", m)
print("Intercept =", c)

plt.show()
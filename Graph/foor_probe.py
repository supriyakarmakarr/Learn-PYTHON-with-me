import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import UnivariateSpline

x = np.array([
    3.289, 3.226, 3.165, 3.106, 3.049, 2.994,
    2.941, 2.890, 2.841, 2.793, 2.747, 2.703
])

y = np.array([
    0.260, 0.264, 0.230, 0.241, 0.196, 0.140,
    0.078, 0.012, -0.055, -0.125, -0.200, -0.277
])

order = np.argsort(x)
x = x[order]
y = y[order]

spline = UnivariateSpline(x, y, s=0.002)

x_smooth = np.linspace(x.min(), x.max(), 500)
y_smooth = spline(x_smooth)

fig, ax = plt.subplots(figsize=(9, 6))

ax.scatter(x, y, s=40, label='Experimental Data')
ax.plot(x_smooth, y_smooth, linewidth=2, label='Best Fit Curve')

ax.spines['bottom'].set_position(('data', 0))
ax.spines['top'].set_visible(False)
ax.spines['left'].set_position(('data', x.min()))
ax.spines['right'].set_visible(False)

ax.xaxis.set_ticks_position('bottom')

ax.set_xlabel(r'$1000/T\;(K^{-1})$', fontsize=12)
ax.set_ylabel(r'$\log_{10}(R)$', fontsize=12)

ax.set_title(r'$\log_{10}(R)$ vs $1000/T$')

ax.set_ylim(-0.35, 0.35)

ax.grid(True, alpha=0.3)
ax.legend()

plt.tight_layout()
plt.show()
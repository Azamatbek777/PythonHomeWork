import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


# 1. Basic Plotting
x = np.linspace(-10, 10, 100)
y = x**2 - 4*x + 4

plt.figure()
plt.plot(x, y)
plt.title("f(x) = x^2 - 4x + 4")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()


# 2. Sine va Cosine
x = np.linspace(0, 2*np.pi, 100)

plt.figure()
plt.plot(x, np.sin(x), label="sin(x)")
plt.plot(x, np.cos(x), label="cos(x)")
plt.title("sin(x) va cos(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.grid()
plt.show()


# 3. Subplots
fig, ax = plt.subplots(2, 2)

x = np.linspace(0, 5, 100)

ax[0, 0].plot(x, x**3)
ax[0, 0].set_title("x^3")

ax[0, 1].plot(x, np.sin(x))
ax[0, 1].set_title("sin(x)")

ax[1, 0].plot(x, np.exp(x))
ax[1, 0].set_title("e^x")

x2 = np.linspace(0, 5, 100)
ax[1, 1].plot(x2, np.log(x2 + 1))
ax[1, 1].set_title("log(x+1)")

plt.tight_layout()
plt.show()


# 4. Scatter Plot
x = np.random.uniform(0, 10, 100)
y = np.random.uniform(0, 10, 100)

plt.figure()
plt.scatter(x, y)
plt.title("Random Scatter")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()


# 5. Histogram
data = np.random.normal(0, 1, 1000)

plt.figure()
plt.hist(data, bins=30, alpha=0.5)
plt.title("Histogram")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()


# 6. 3D Plot
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.cos(X**2 + Y**2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z)
ax.set_title("3D Surface")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
plt.show()


# 7. Bar Chart
products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
sales = [200, 150, 250, 175, 225]

plt.figure()
plt.bar(products, sales)
plt.title("Sales Data")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()


# 8. Stacked Bar Chart
periods = ['T1', 'T2', 'T3', 'T4']
cat_A = np.array([10, 15, 20, 25])
cat_B = np.array([5, 10, 15, 10])
cat_C = np.array([8, 12, 10, 15])

plt.figure()
plt.bar(periods, cat_A, label="Category A")
plt.bar(periods, cat_B, bottom=cat_A, label="Category B")
plt.bar(periods, cat_C, bottom=cat_A+cat_B, label="Category C")

plt.title("Stacked Bar Chart")
plt.xlabel("Time")
plt.ylabel("Value")
plt.legend()
plt.show()

# Draw a circle and a rectangle using matplotlib

import matplotlib.pyplot as plt

fig, c = plt.subplots()

# Draw a circle (center at (0.5, 0.5), radius 0.2)
circle = plt.Circle((0.5, 0.5), 0.2, color='blue', fill=False)
c.add_patch(circle)

# Draw a rectangle (bottom left at (0.1, 0.1), width 0.3, height 0.2)
rectangle = plt.Rectangle((0.1, 0.1), 0.3, 0.2, color='red', fill=False)
c.add_patch(rectangle)

c.set_aspect('equal')
c.set_xlim(0, 1)
c.set_ylim(0, 1)
plt.show()
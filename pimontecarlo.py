import random as rd
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.patches as patch

x = np.linspace(0, 1, 200)
y = np.sqrt(0.25 - (x - 0.5) ** 2) + 0.5
neg_y = -np.sqrt(0.25 - (x - 0.5) ** 2) + 0.5

fig, ax = plt.subplots()
ax.plot(x, y, 'blue')
ax.plot(x, neg_y, 'blue')
rect = patch.Rectangle((0, 0), 1, 1, linewidth=1, fill=False)
ax.add_patch(rect)
ax.axis('equal')
ax.axis('off')

plt.ion()

TOTAL = 100_000
BATCH = 1000       # generate and draw this many points at a time

inside = 0
outside = 0

for _ in range(TOTAL // BATCH):
    # Generate a whole batch at once with numpy
    xs = np.random.uniform(0, 1, BATCH)
    ys = np.random.uniform(0, 1, BATCH)

    dist = (xs - 0.5) ** 2 + (ys - 0.5) ** 2
    mask = dist < 0.25  # True = inside circle

    inside += mask.sum()
    outside += (~mask).sum()

    # One scatter call per batch instead of 1000 ax.plot calls
    ax.scatter(xs[mask],  ys[mask],  color='red',   s=0.5)
    ax.scatter(xs[~mask], ys[~mask], color='green', s=0.5)

    pi = 4 * inside / (inside + outside)
    ax.set_title(r"$\pi$ = " + f"{pi:.7f}  (n={inside+outside:,})")
    plt.pause(0.001)

plt.ioff()
plt.show()
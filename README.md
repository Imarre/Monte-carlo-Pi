Monte Carlo Pi Simulation
A Python simulation that estimates the value of π using the Monte Carlo method. Random points are sampled inside a unit square, and the ratio of points falling within an inscribed circle is used to approximate π. The simulation runs in real time with a live animated visualization.
How it works
A circle of radius 0.5 is inscribed in a 1×1 square. Random points are generated uniformly across the square. Since the area of the circle is π/4 and the area of the square is 1, the proportion of points landing inside the circle converges to π/4 as the sample size grows. Multiplying by 4 gives the estimate of π.
π≈4×points inside circletotal points\pi \approx 4 \times \frac{\text{points inside circle}}{\text{total points}}π≈4×total pointspoints inside circle​
Features

Real-time animated visualization using Matplotlib
Vectorized point generation with NumPy for performance
Displays current π estimate and sample size as the simulation runs
Color-coded points — red for inside the circle, green for outside

Requirements
numpy
matplotlib
Install with:
bashpip install numpy matplotlib
Usage
bashpython pimontecarlo.py
Notes
Monte Carlo convergence is slow by nature — error decreases at a rate of 1/√n. Expect roughly 2–3 correct decimal places with 100,000 points. Increase TOTAL in the script for higher precision at the cost of runtime.

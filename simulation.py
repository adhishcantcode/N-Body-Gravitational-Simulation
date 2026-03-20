"""
3-Body N-Body Gravitational Simulation

Simulates gravitational interaction between celestial bodies
using Newtonian physics and semi-implicit Euler integration.
"""

import numpy as np
import matplotlib.pyplot as plt
import csv

# Constants
G = 1.0
dt = 0.01
steps = 2000
softening = 1e-5

# Body Class
class Body:
    def __init__(self, position, velocity, mass):
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)
        self.mass = mass

# Initialize bodies
bodies = [
    Body([0, 0], [0, 0], 1000),   # Sun (fixed)
    Body([5, 0], [0, 8], 1),      # Planet 1
    Body([-8, 0], [0, -6], 2)     # Planet 2
]

trajectories = [[] for _ in bodies]

# Compute forces
def compute_forces(bodies):
    forces = [np.zeros(2) for _ in bodies]

    for i in range(len(bodies)):
        for j in range(len(bodies)):
            if i == j:
                continue

            diff = bodies[j].position - bodies[i].position
            distance = np.linalg.norm(diff) + softening

            force_mag = G * bodies[i].mass * bodies[j].mass / (distance ** 2)
            force_dir = diff / distance

            forces[i] += force_dir * force_mag

    return forces

# Simulation loop
for step in range(steps):
    forces = compute_forces(bodies)

    for i, body in enumerate(bodies):

        # Keep Sun fixed
        if i == 0:
            trajectories[i].append(body.position.copy())
            continue

        acceleration = forces[i] / body.mass

        # Semi-implicit Euler
        body.velocity += acceleration * dt
        body.position += body.velocity * dt

        trajectories[i].append(body.position.copy())

# Save CSV
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time_step", "body_id", "x", "y"])

    for body_id, traj in enumerate(trajectories):
        for t, pos in enumerate(traj):
            writer.writerow([t, body_id, pos[0], pos[1]])

# Plot
plt.style.use('seaborn-v0_8')
plt.figure(figsize=(6, 6))

labels = ["Sun", "Planet 1", "Planet 2"]
colors = ["orange", "blue", "red"]

for i, traj in enumerate(trajectories):
    traj = np.array(traj)

    plt.plot(traj[:, 0], traj[:, 1], color=colors[i], label=labels[i])

    if i == 0:
        plt.scatter(traj[0][0], traj[0][1], color=colors[i], s=120)
    else:
        plt.scatter(traj[0][0], traj[0][1], color=colors[i], s=60)

plt.title("3-Body Gravitational Simulation (N-Body System)")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.legend()
plt.axis("equal")
plt.grid()

plt.savefig("trajectory_plot.png", dpi=300)
plt.show()
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# simulation settings
dt = 0.01                               # size of time step
steps = 1000                            # no. time steps
annihilation_distance = 0.02            # threshold for vortex-antivortex annihilation
trail_length = 100                      # number of steps to show in trail

# initialize vortices: [x, y], circulation (+1 or -1)
positions = np.array([[0.3, 0.5], [0.7, 0.5], [0.5, 0.7], [0.5, 0.3]])
circulations = np.array([1, -1, 1, -1])

# store history
trajectory = [positions.copy()]
circulation_history = [circulations.copy()]

## simulate vortex motion
# function to calculate velocity of vortex at a given time
def vortex_velocity(i, positions, circulations):
    vi = np.zeros(2)
    for j in range(len(positions)):
        if i != j:
            r_ij = positions[i] - positions[j]
            r_squared = np.dot(r_ij, r_ij)
            if r_squared == 0:
                continue
            perp = np.array([-r_ij[1], r_ij[0]])
            vi += circulations[j] * perp / r_squared
    return vi / (2 * np.pi)

# simulate vortex movement
for _ in range(steps):
    new_positions = positions.copy()
    alive_indices = list(range(len(positions)))

    # update positions of vortices
    for i in alive_indices:
        v = vortex_velocity(i, positions, circulations)
        new_positions[i] += dt * v

    # check for annihilations
    to_remove = set()
    for i in range(len(new_positions)):
        for j in range(i + 1, len(new_positions)):
            if circulations[i] * circulations[j] < 0:
                dist = np.linalg.norm(new_positions[i] - new_positions[j])
                if dist < annihilation_distance:
                    to_remove.update([i, j])

    mask = [i not in to_remove for i in range(len(new_positions))]
    positions = new_positions[mask]
    circulations = circulations[mask]

    trajectory.append(positions.copy())
    circulation_history.append(circulations.copy())

# convert trajectory history to consistent array
max_vortices = max(len(p) for p in trajectory)
filled_trajectory = np.full((steps + 1, max_vortices, 2), np.nan)
filled_circulations = np.full((steps + 1, max_vortices), np.nan)
for t in range(steps + 1):
    n = len(trajectory[t])
    filled_trajectory[t, :n] = trajectory[t]
    filled_circulations[t, :n] = circulation_history[t]


## create the animation
fig, ax = plt.subplots()
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
scat = ax.scatter([], [], s=100)

trail_lines = [ax.plot([], [], lw=1, alpha=0.6)[0] for _ in range(max_vortices)]


def update(frame):
    pos = filled_trajectory[frame]
    circ = filled_circulations[frame]
    valid = ~np.isnan(pos[:, 0])
    pos = pos[valid]
    circ = circ[valid]

    colors = ['red' if c > 0 else 'blue' for c in circ]
    scat.set_offsets(pos)
    scat.set_color(colors)

    # update trails
    for i, line in enumerate(trail_lines):
        if i >= len(pos):
            line.set_data([], [])
            continue
        trail_start = max(0, frame - trail_length)
        trail = filled_trajectory[trail_start:frame + 1, i]
        valid_trail = ~np.isnan(trail[:, 0])
        trail = trail[valid_trail]
        if len(trail) > 0:
            line.set_data(trail[:, 0], trail[:, 1])
        else:
            line.set_data([], [])

    return [scat] + trail_lines


ani = animation.FuncAnimation(fig, update, frames=steps + 1, interval=20, blit=True)
plt.close(fig)  # prevent static image display in notebook

ani

ani.save('vortex_simulation.mp4', fps=30, dpi=200)


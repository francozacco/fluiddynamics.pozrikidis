import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation



def path_lines_vel(x, y, t):
    ux = x - y + (0.5 * x * (math.e**(-t)))
    uy = x - y + (0.5 * y * (math.e**(t)))
    return ux, uy


def compute_streamline(x0, y0, t):
    n_steps = 400
    dt = 0.01

    x_path = [x0]
    y_path = [y0]

    x, y = x0, y0
    for _ in range(1, n_steps):
        ux, uy = path_lines_vel(x, y, t)
        um = math.sqrt(ux**2 + uy**2)
        x1 = x + ux * dt
        y1 = y + uy * dt
        t1 = t + dt
        ux1, uy1 = path_lines_vel(x1, y1, t1)
        x = x + (0.5 * dt * (ux + ux1))
        y = y + (0.5 * dt * (uy + uy1))

        x_path.append(x)
        y_path.append(y)

    return x_path, y_path

def main():
    xs = np.linspace(-5, 5, 10)
    ys = np.linspace(-5, 5, 10)
    seeds = [(x, y) for x in xs for y in ys]

    fig, ax = plt.subplots(figsize=(6, 6))
    lines = [ax.plot([], [], lw=1.5, color="royalblue")[0] for _ in seeds]
    ax.set_xlim(-8, 8)
    ax.set_ylim(-8, 8)
    ax.set_title("Time-Evolving Streamlines")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True)


    def update(frame):
        t = frame * 0.1
        for line, (x0, y0) in zip(lines, seeds):
            x_path, y_path = compute_streamline(x0, y0, t)
            line.set_data(x_path, y_path)
        ax.set_title(f"Time-Evolving Streamlines (t = {t:.2f})")
        return lines

    ani = FuncAnimation(fig, update, frames=50, interval=100)
    plt.show()


if __name__ == "__main__":
    main()
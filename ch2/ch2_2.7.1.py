import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def rho_fn(x, t):
    return np.exp(-((x - t)**2))

def next_rho_fn(x_i, x_i_1, rho_i_k, rho_i_1_k, delta_t):
    return rho_i_k - ((delta_t / (x_i - x_i_1)) * (rho_i_k - rho_i_1_k))


def main():
    k_end = 2000
    delta_t = 0.001
    a, b = -3, 3
    X = np.arange(a, b, step=0.001)
    T = np.linspace(0, k_end * delta_t, k_end)
    rho_t0 = rho_fn(X, 0)
    rho_a = rho_fn(a, T)
    
    fig, ax = plt.subplots(figsize=(6, 6))
    line = ax.plot([], [], lw=1.5, color="royalblue")[0]
    ax.set_xlim(a, b)
    ax.set_ylim(0, np.max(rho_t0) + 0.1)
    ax.set_xlabel("x")
    ax.set_ylabel("rho")
    ax.grid(True)
    
    rho = [rho_t0]
    for k in range(len(T)):
        rho_i = [rho_a[k]]
        for i in range(1, len(X)):
            rho_i.append(
                next_rho_fn(X[i], X[i - 1], rho[k][i], rho[k][i - 1], delta_t)
            )
        rho.append(rho_i)

    def update(frame):
        t = frame * delta_t
        line.set_data(X, rho[frame])
        ax.set_title(f"Time-evolving density (t = {t:.2f})")
        return [line]

    ani = FuncAnimation(fig, update, frames=k_end, interval=10, repeat=False)
    plt.show()


if __name__ == "__main__":
    main()
import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def u_fn(x, eps, L):
    U = 1
    return U * (1 + (eps * np.cos(2 * math.pi * x / L))) 


def next_rho_fn(x_i, x_i_1, rho_i_k, rho_i_1_k, delta_t, eps, L):
    u_i_k = u_fn(x_i, eps, L)
    u_i_1_k = u_fn(x_i_1, eps, L)
    return rho_i_k - (
        (delta_t / (x_i - x_i_1)) * ((rho_i_k * u_i_k) - (rho_i_1_k * u_i_1_k))
    )


def main():
    eps = 0.4
    L = 1
    k_end = 3000
    delta_t = 0.0005
    X = np.arange(0, L, step=0.001)
    T = np.linspace(0, k_end * delta_t, k_end)

    rho_t0 = np.ones_like(X)
    rho_a = np.ones_like(T)
    
    fig, ax = plt.subplots(figsize=(6, 6))
    line = ax.plot([], [], lw=1.5, color="royalblue")[0]
    ax.set_xlim(0, L)
    ax.set_xlabel("x")
    ax.set_ylabel("rho")
    ax.grid(True)
    
    rho = [rho_t0]
    for k in range(len(T)):
        rho_i = [rho_a[k]]
        for i in range(1, len(X)):
            rho_i.append(
                next_rho_fn(
                    X[i],
                    X[i - 1],
                    rho[k][i],
                    rho[k][i - 1],
                    delta_t,
                    eps,
                    L
                )
            )
        rho.append(rho_i)
    ax.set_ylim(np.min(np.array(rho)) + 0.1,  np.max(np.array(rho)) + 0.1)

    def update(frame):
        t = frame * delta_t
        line.set_data(X, rho[frame])
        ax.set_title(f"Time-evolving density (t = {t:.2f})")
        return [line]

    ani = FuncAnimation(fig, update, frames=k_end, interval=1, repeat=False)
    plt.show()


if __name__ == "__main__":
    main()
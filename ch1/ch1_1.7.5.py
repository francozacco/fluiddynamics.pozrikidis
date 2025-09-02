import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def ux_fn(x, y):
    return (y + 1.5) * (y - 1.5)


def uy_fn(x, y):
    return x**2


def find_intervals(x, y, x_grid_lines, y_grid_lines):
    for kx in range(len(x_grid_lines) - 1):
        if (x - x_grid_lines[kx]) * (x - x_grid_lines[kx + 1]) < 0:
            break
    for ky in range(len(y_grid_lines) - 1):
        if (y - y_grid_lines[ky]) * (y - y_grid_lines[ky + 1]) < 0:
            break
    x_kx, y_ky = x_grid_lines[kx], y_grid_lines[ky]
    x_kxp1, y_kyp1 = x_grid_lines[kx + 1], y_grid_lines[ky + 1]
    return kx, ky, x_kx, y_ky, x_kxp1, y_kyp1


def u_interpolation(x, y, x_grid_lines, y_grid_lines, u_grid):
    kx, ky, x_kx, y_ky, x_kxp1, y_kyp1 = find_intervals(x, y, x_grid_lines, y_grid_lines)

    A00 = (x_kxp1 - x) * (y_kyp1 - y)
    A10 = (x - x_kx) * (y_kyp1 - y)
    A01 = (x_kxp1 - x) * (y - y_ky)
    A11 = (x - x_kx) * (y - y_ky)
    A = A00 + A10 + A01 + A11

    w00 = A00 / A
    w10 = A10 / A
    w01 = A01 / A
    w11 = A11 / A

    ux_kx_ky, uy_kx_ky = u_grid[(kx, ky)]
    ux_kxp1_ky, uy_kxp1_ky = u_grid[(kx+1, ky)]
    ux_kx_kyp1, uy_kx_kyp1 = u_grid[(kx, ky+1)]
    ux_kxp1_kyp1, uy_kxp1_kyp1 = u_grid[(kx+1, ky+1)]

    u_x = (w00 * ux_kx_ky) + (w10 * ux_kxp1_ky) + (w01 * ux_kx_kyp1) + (w11 * ux_kxp1_kyp1)
    u_y = (w00 * uy_kx_ky) + (w10 * uy_kxp1_ky) + (w01 * uy_kx_kyp1) + (w11 * uy_kxp1_kyp1)
    return u_x, u_y

def compute_streamline(x0, y0, x_grid_lines, y_grid_lines, u_grid):
    n_steps = 1000
    dt = 0.01

    x_path = [x0]
    y_path = [y0]

    x, y = x0, y0
    for _ in range(1, n_steps):
        ux_int, uy_int = u_interpolation(x, y, x_grid_lines, y_grid_lines, u_grid)
        x1 = x + (ux_int * dt)
        y1 = y + (uy_int * dt)
        ux_int1, uy_int1 = u_interpolation(x1, y1, x_grid_lines, y_grid_lines, u_grid)
        x = x + (0.5 * dt * (ux_int + ux_int1))
        y = y + (0.5 * dt * (uy_int + uy_int1))
        if x > 1.3 or x < -1.3:
            break
        if y > 1 or y < -1:
            break

        x_path.append(x)
        y_path.append(y)

    return x_path, y_path

def main():
    ax = -1.3
    ay = -1
    bx = 1.3
    by = 1
    Nx = 16
    Ny = 8
    
    Dx = (bx - ax)/Nx
    Dy = (by - ay)/Ny
    
    fig, _ax = plt.subplots(figsize=(6, 6))
    
    u_grid = {}
    xy_grid = {}
    x_grid_lines = np.arange(ax, bx + Dx, Dx)
    y_grid_lines = np.arange(ay, by + Dy, Dy)
    for ky, y_ky in enumerate(y_grid_lines):
        for kx, x_kx in enumerate(x_grid_lines):
            xy_grid[(kx, ky)] = [x_kx, y_ky]
            u_grid[(kx, ky)] = [ux_fn(x_kx, y_ky), uy_fn(x_kx, y_ky)]


    x_seeds = np.linspace(-1.3, 1.3, 30)
    for x0 in x_seeds:
        x_path, y_path = compute_streamline(
            x0, -1, x_grid_lines, y_grid_lines, u_grid
        )
        _ax.plot(x_path, y_path, lw=1.5, color="#1f77b4")

    y_seeds = np.linspace(-1, 1, 30)
    for y0 in y_seeds:
        x_path, y_path = compute_streamline(
            1.29, y0, x_grid_lines, y_grid_lines, u_grid
        )
        _ax.plot(x_path, y_path, lw=1.5, color="#1f77b4")

    _ax.set_title("Streamlines for interpolated points")
    _ax.set_xlabel("x")
    _ax.set_ylabel("y")
    _ax.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
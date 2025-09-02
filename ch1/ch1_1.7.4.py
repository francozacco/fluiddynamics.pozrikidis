import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def ux_fn(x, y):
    return (y + 1.5) * (y - 1.5)


def uy_fn(x, y):
    return x**2


def u_interpolation(i, j, x, y, xy_grid, u_grid):
    x_kx, y_ky = xy_grid[(i, j)]
    x_kxp1, y_kyp1 = xy_grid[(i + 1, j + 1)]

    A00 = (x_kxp1 - x) * (y_kyp1 - y)
    A10 = (x - x_kx) * (y_kyp1 - y)
    A01 = (x_kxp1 - x) * (y - y_ky)
    A11 = (x - x_kx) * (y - y_ky)
    A = A00 + A10 + A01 + A11

    w00 = A00 / A
    w10 = A10 / A
    w01 = A01 / A
    w11 = A11 / A

    ux_kx_ky, uy_kx_ky = u_grid[(i, j)]
    ux_kxp1_ky, uy_kxp1_ky = u_grid[(i+1, j)]
    ux_kx_kyp1, uy_kx_kyp1 = u_grid[(i, j+1)]
    ux_kxp1_kyp1, uy_kxp1_kyp1 = u_grid[(i+1, j+1)]

    u_x = (w00 * ux_kx_ky) + (w10 * ux_kxp1_ky) + (w01 * ux_kx_kyp1) + (w11 * ux_kxp1_kyp1)
    u_y = (w00 * uy_kx_ky) + (w10 * uy_kxp1_ky) + (w01 * uy_kx_kyp1) + (w11 * uy_kxp1_kyp1)
    return u_x, u_y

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
    for ky, y_ky in enumerate(np.arange(ay, by + Dy, Dy)):
        for kx, x_kx in enumerate(np.arange(ax, bx + Dx, Dx)):
            xy_grid[(kx, ky)] = [x_kx, y_ky]
            u_grid[(kx, ky)] = [ux_fn(x_kx, y_ky), uy_fn(x_kx, y_ky)]

    for j in range(0, Ny):
        for i in range(0, Nx):
            x_kx, y_ky = xy_grid[(i, j)]
            x_kxp1, y_kyp1 = xy_grid[(i + 1, j + 1)]
            x = 0.5 * (x_kx + x_kxp1)  
            y = 0.5 * (y_ky + y_kyp1)

            ux_int, uy_int = u_interpolation(i, j, x, y, xy_grid, u_grid)    
            dx, dy = ux_int/Nx, uy_int/Ny
            label = None
            if i == Nx - 1 and j == Ny - 1:
                label = "Interpolated velocities"
            _ax.arrow(x, y, dx, dy, head_width=2 * 0.01, label=label)

            ux_kx_ky, uy_kx_ky = u_grid[(i, j)]
            dx, dy = ux_kx_ky/Nx, uy_kx_ky/Ny
            label = None
            if i == Nx - 1 and j == Ny - 1:
                label = "Known velocities"
            _ax.arrow(
                x_kx, y_ky, dx, dy, head_width=2 * 0.01, color="0.8", label=label
            )
    
    _ax.set_title("Interpolated velocity field")
    _ax.set_xlabel("x")
    _ax.set_ylabel("y")
    _ax.set_xticks(np.arange(ax, bx + Dx, Dx))
    _ax.set_yticks(np.arange(ay, by + Dy, Dy))
    _ax.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
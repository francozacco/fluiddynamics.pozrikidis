import math
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation


def ux_fn(x, y, w):
    return math.cos(w * x) * math.cos(w * y)


def uy_fn(x, y, w):
    return math.sin(w * x) * math.sin(w * x)


def compute_L(u_grid, xy_grid, x_grid_lines, y_grid_lines):
    Lxx, Lxy, Lyx, Lyy = {}, {}, {}, {}

    # Central points
    for i in range(1, len(x_grid_lines)-1):
        for j in range(1, len(y_grid_lines)-1):
            ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
            ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
            ux_im1_j, uy_im1_j  = u_grid[i - 1, j]
            ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

            x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
            x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
            x_im1_j, y_im1_j = xy_grid[i - 1, j]
            x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

            Lxx[i, j] = (ux_ip1_j - ux_im1_j) / (x_ip1_j - x_im1_j)
            Lxy[i, j] = (uy_ip1_j - uy_im1_j) / (x_ip1_j - x_im1_j)
            Lyx[i, j] = (ux_i_jp1 - ux_i_jm1) / (y_i_jp1 - y_i_jm1)
            Lyy[i, j] = (uy_i_jp1 - uy_i_jm1) / (y_i_jp1 - y_i_jm1)

    # Left wall
    i = 0
    for j in range(1, len(y_grid_lines)-1):
        ux_i_j, uy_i_j  = u_grid[i, j]
        ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
        ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
        ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

        x_i_j, y_i_j = xy_grid[i, j]
        x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
        x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
        x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

        Lxx[i, j] = (ux_ip1_j - ux_i_j) / (x_ip1_j - x_i_j)
        Lxy[i, j] = (uy_ip1_j - uy_i_j) / (x_ip1_j - x_i_j)
        Lyx[i, j] = (ux_i_jp1 - ux_i_jm1) / (y_i_jp1 - y_i_jm1)
        Lyy[i, j] = (uy_i_jp1 - uy_i_jm1) / (y_i_jp1 - y_i_jm1)

    # Bottom wall
    j = 0
    for i in range(1, len(x_grid_lines)-1):
        ux_i_j, uy_i_j  = u_grid[i, j]
        ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
        ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
        ux_im1_j, uy_im1_j  = u_grid[i - 1, j]

        x_i_j, y_i_j = xy_grid[i, j]
        x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
        x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
        x_im1_j, y_im1_j = xy_grid[i - 1, j]

        Lxx[i, j] = (ux_ip1_j - ux_im1_j) / (x_ip1_j - x_im1_j)
        Lxy[i, j] = (uy_ip1_j - uy_im1_j) / (x_ip1_j - x_im1_j)
        Lyx[i, j] = (ux_i_jp1 - ux_i_j) / (y_i_jp1 - y_i_j)
        Lyy[i, j] = (uy_i_jp1 - uy_i_j) / (y_i_jp1 - y_i_j)

    # Right wall
    i = len(x_grid_lines) - 1
    for j in range(1, len(y_grid_lines)-1):
        ux_i_j, uy_i_j  = u_grid[i, j]
        ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
        ux_im1_j, uy_im1_j  = u_grid[i - 1, j]
        ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

        x_i_j, y_i_j = xy_grid[i, j]
        x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
        x_im1_j, y_im1_j = xy_grid[i - 1, j]
        x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

        Lxx[i, j] = (ux_i_j - ux_im1_j) / (x_i_j - x_im1_j)
        Lxy[i, j] = (uy_i_j - uy_im1_j) / (x_i_j - x_im1_j)
        Lyx[i, j] = (ux_i_jp1 - ux_i_jm1) / (y_i_jp1 - y_i_jm1)
        Lyy[i, j] = (uy_i_jp1 - uy_i_jm1) / (y_i_jp1 - y_i_jm1)

    # Top wall
    j = len(y_grid_lines) - 1
    for i in range(1, len(x_grid_lines)-1):
        ux_i_j, uy_i_j  = u_grid[i, j]
        ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
        ux_im1_j, uy_im1_j  = u_grid[i - 1, j]
        ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

        x_i_j, y_i_j = xy_grid[i, j]
        x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
        x_im1_j, y_im1_j = xy_grid[i - 1, j]
        x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

        Lxx[i, j] = (ux_ip1_j - ux_im1_j) / (x_ip1_j - x_im1_j)
        Lxy[i, j] = (uy_ip1_j - uy_im1_j) / (x_ip1_j - x_im1_j)
        Lyx[i, j] = (ux_i_j - ux_i_jm1) / (y_i_j - y_i_jm1)
        Lyy[i, j] = (uy_i_j - uy_i_jm1) / (y_i_j - y_i_jm1)
    
    # Corner points
    i = j = 0
    ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
    ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
    ux_i_j, uy_i_j  = u_grid[i, j]

    x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
    x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
    x_i_j, y_i_j = xy_grid[i, j]

    Lxx[i, j] = (ux_ip1_j - ux_i_j) / (x_ip1_j - x_i_j)
    Lxy[i, j] = (uy_ip1_j - uy_i_j) / (x_ip1_j - x_i_j)
    Lyx[i, j] = (ux_i_jp1 - ux_i_j) / (y_i_jp1 - y_i_j)
    Lyy[i, j] = (uy_i_jp1 - uy_i_j) / (y_i_jp1 - y_i_j)

    i = 0
    j = len(y_grid_lines) - 1
    ux_ip1_j, uy_ip1_j  = u_grid[i + 1, j]
    ux_i_j, uy_i_j  = u_grid[i, j]
    ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

    x_ip1_j, y_ip1_j = xy_grid[i + 1, j]
    x_i_j, y_i_j = xy_grid[i, j]
    x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

    Lxx[i, j] = (ux_ip1_j - ux_i_j) / (x_ip1_j - x_i_j)
    Lxy[i, j] = (uy_ip1_j - uy_i_j) / (x_ip1_j - x_i_j)
    Lyx[i, j] = (ux_i_j - ux_i_jm1) / (y_i_j - y_i_jm1)
    Lyy[i, j] = (uy_i_j - uy_i_jm1) / (y_i_j - y_i_jm1)

    i = len(x_grid_lines) - 1
    j = 0
    ux_i_j, uy_i_j  = u_grid[i, j]
    ux_i_jp1, uy_i_jp1  = u_grid[i, j + 1]
    ux_im1_j, uy_im1_j  = u_grid[i - 1, j]

    x_i_j, y_i_j = xy_grid[i, j]
    x_i_jp1, y_i_jp1 = xy_grid[i, j + 1]
    x_im1_j, y_im1_j = xy_grid[i - 1, j]

    Lxx[i, j] = (ux_i_j - ux_im1_j) / (x_i_j - x_im1_j)
    Lxy[i, j] = (uy_i_j - uy_im1_j) / (x_i_j - x_im1_j)
    Lyx[i, j] = (ux_i_jp1 - ux_i_j) / (y_i_jp1 - y_i_j)
    Lyy[i, j] = (uy_i_jp1 - uy_i_j) / (y_i_jp1 - y_i_j)

    i = len(x_grid_lines) - 1
    j = len(y_grid_lines) - 1
    ux_i_j, uy_i_j  = u_grid[i, j]
    ux_im1_j, uy_im1_j  = u_grid[i - 1, j]
    ux_i_jm1, uy_i_jm1  = u_grid[i, j - 1]

    x_i_j, y_i_j = xy_grid[i, j]
    x_im1_j, y_im1_j = xy_grid[i - 1, j]
    x_i_jm1, y_i_jm1 = xy_grid[i, j - 1]

    Lxx[i, j] = (ux_i_j - ux_im1_j) / (x_i_j - x_im1_j)
    Lxy[i, j] = (uy_i_j - uy_im1_j) / (x_i_j - x_im1_j)
    Lyx[i, j] = (ux_i_j - ux_i_jm1) / (y_i_j - y_i_jm1)
    Lyy[i, j] = (uy_i_j - uy_i_jm1) / (y_i_j - y_i_jm1)

    return Lxx, Lxy, Lyx, Lyy


def compute_vars(x_grid_lines, y_grid_lines, Lxx, Lxy, Lyx, Lyy):
    epsilon = 0.0001

    roe, omega, strain1, strain2 = {}, {}, {}, {}
    Exx, Exy, Eyx, Eyy = {}, {}, {}, {}
    egv1x, egv1y = {}, {}
    egv2x, egv2y = {}, {}
    for i in range(len(x_grid_lines)):
        for j in range(len(y_grid_lines)):
            roe[i, j] = Lxx[i, j] + Lyy[i, j]
            omega[i, j] = Lxy[i, j] - Lyx[i, j]
            Exx[i, j] = Lxx[i, j] - (0.5 * roe[i,j])
            Exy[i, j] = 0.5 * (Lxy[i, j] + Lyx[i, j])
            Eyx[i, j] = Exy[i, j]
            Eyy[i, j] = Lyy[i, j] - (0.5 * roe[i, j])

            G = math.sqrt((Exx[i, j]**2) + (Exy[i, j]**2))
            strain1[i, j] = G 
            strain2[i, j] = -G

            if abs(Exy[i, j]) < epsilon: # E is diagonal
                if (abs(Exx[i, j] - strain1[i,j])) > epsilon:
                    egv1x[i, j] = 0
                    egv1y[i, j] = 1
                else:
                    egv1x[i, j] = 1
                    egv1y[i, j] = 0
                if (abs(Exx[i, j] - strain2[i,j])) > epsilon:
                    egv2x[i, j] = 0
                    egv2y[i, j] = 1
                else:
                    egv2x[i, j] = 1
                    egv2y[i, j] = 0
            else:
                egv1x[i, j] = 1.0
                egv1y[i, j] = -(Exx[i, j] - strain1[i, j]) / Exy[i, j]
                egv2x[i, j] = 1.0
                egv2y[i, j] = -(Exx[i, j] - strain2[i,j]) / Exy[i, j]

            fc1 = 1.0 / math.sqrt((egv1x[i, j]**2) + (egv1y[i, j]**2))
            egv1x[i, j] = fc1 * egv1x[i, j]
            egv1y[i, j] = fc1 * egv1y[i, j]
            fc2 = 1.0 / math.sqrt((egv2x[i, j]**2) + (egv2y[i, j]**2))
            egv2x[i, j] = fc2 * egv2x[i, j]
            egv2y[i, j] = fc2 * egv2y[i, j]

    return roe, omega, strain1, strain2, egv1x, egv1y, egv2x, egv2y


def plot_3d(var, x_grid_lines, y_grid_lines, label):
    X, Y = np.meshgrid(x_grid_lines, y_grid_lines, indexing="ij")
    Z = np.zeros_like(X, dtype=float)
    for (i, j), value in var.items():
        Z[i, j] = value

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    surf = ax.plot_surface(X, Y, Z, cmap="viridis")

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel(label)
    fig.colorbar(surf, shrink=0.5, aspect=10)


def plot_vectors(x_var, y_var, x_grid_lines, y_grid_lines, title):
    X, Y = np.meshgrid(x_grid_lines, y_grid_lines, indexing="ij")
    U = np.zeros_like(X, dtype=float)
    V = np.zeros_like(Y, dtype=float)

    for (i, j), value in x_var.items():
        U[i, j] = value
    for (i, j), value in y_var.items():
        V[i, j] = value

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.quiver(X, Y, U, V)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title(title)


def main():
    ax = -2
    bx = 2
    ay = -2
    by = 2
    Dx = 0.2
    Dy = 0.2

    u_grid = {}
    xy_grid = {}
    x_grid_lines = np.arange(ax, bx, Dx)
    y_grid_lines = np.arange(ay, by, Dy)
    wx = 2 * math.pi / (bx - ax)
    wy = 2 * math.pi / (by - ay)
    for ky, y_ky in enumerate(y_grid_lines):
        for kx, x_kx in enumerate(x_grid_lines):
            xy_grid[(kx, ky)] = [x_kx, y_ky]
            u_grid[(kx, ky)] = [ux_fn(x_kx, y_ky, wx), uy_fn(x_kx, y_ky, wy)]

    Lxx, Lxy, Lyx, Lyy = compute_L(u_grid, xy_grid, x_grid_lines, y_grid_lines)

    (
        roe,
        omega,
        strain1,
        strain2,
        egv1x,
        egv1y,
        egv2x,
        egv2y
    ) = compute_vars(x_grid_lines, y_grid_lines, Lxx, Lxy, Lyx, Lyy)
    
    plot_3d(roe, x_grid_lines, y_grid_lines, "roe")
    plot_3d(omega, x_grid_lines, y_grid_lines, "vorticity")
    plot_3d(strain1, x_grid_lines, y_grid_lines, "first rate of strain")
    plot_3d(strain2, x_grid_lines, y_grid_lines, "second rate of strain")
    plot_vectors(egv1x, egv1y, x_grid_lines, y_grid_lines, "eigenvector 1")
    plot_vectors(egv2x, egv2y, x_grid_lines, y_grid_lines, "eigenvector 2")

    plt.show()


if __name__ == "__main__":
    main()
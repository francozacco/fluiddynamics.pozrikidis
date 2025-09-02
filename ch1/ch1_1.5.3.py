import math
import matplotlib.pyplot as plt


def path_lines_vel(x, y, t):
    xi = 1
    ux = xi * (x + (0.5 * y))
    uy = xi * ((0.5 * x) - y)
    return ux, uy


def main():
    n_steps = 1500
    ds = 0.01
    xstart_list = [n for n in range(1, 11)] + [0 for n in range(1, 11)]
    ystart_list = [0 for n in range(1, 11)] + [n for n in range(1, 11)]
    
    fig = plt.figure(figsize=(15, 10))

    for i in range(len(xstart_list)):
        xplot, yplot = [], []
        
        x0, y0 = xstart_list[i], ystart_list[i]
        xplot.append(x0)
        yplot.append(y0)

        x, y, t = x0, y0, 0
        for _ in range(1, n_steps):
            ux, uy = path_lines_vel(x, y, t)
            um = math.sqrt(ux**2 + uy**2)
            dt = ds/um
            x1 = x + ux * dt
            y1 = y + uy * dt
            t1 = t + dt
            ux1, uy1 = path_lines_vel(x1, y1, t1)
            x = x + (0.5 * dt * (ux + ux1))
            y = y + (0.5 * dt * (uy + uy1))
            t = t + dt

            xplot.append(x)
            yplot.append(y)

        plt.plot(xplot, yplot, color="royalblue")
    plt.title("Problem 1.5.3")
    plt.xlim(0, 10)
    plt.ylim(0, 5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.show()


if __name__ == "__main__":
    main()
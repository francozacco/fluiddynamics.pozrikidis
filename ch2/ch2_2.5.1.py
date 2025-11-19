import math
import matplotlib.pyplot as plt
import numpy as np


def approx_fn(h):
    return ((math.e**(h)) - 2 + (math.e**(-h)))/(h**2)


def main():
    h_list = [0.16, 0.08, 0.04, 0.02, 0.01]
    fig, ax = plt.subplots(figsize=(6, 6))



    ax.semilogy([0], [1], "o", label="exact") # 'o--')

    for h in h_list:
        ax.semilogy([0], [approx_fn(h)], "o", label=f"h: {h}")

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(which="minor", color="0.9")
    ax.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
import math
import numpy as np


def fn_u(eta, a_b):
    first_term = (a_b**2) * (math.cos(eta)**2)
    second_term = math.sin(eta)**2
    return 1 / (first_term + second_term)


def compute_Q(N, a_b):
    eta_arr = np.linspace(0, 2*math.pi, N)
    Q = 0
    for i in range(len(eta_arr) - 1):
        Q += (
            (fn_u(eta_arr[i], a_b) + fn_u(eta_arr[i+1], a_b))
            * (eta_arr[i+1] - eta_arr[i])
        )

    return Q * (1 / (4 * math.pi)) * a_b


def main():
    N = 32
    a_b = 8

    for a_b in [1, 2, 4, 8]:
        for N in [8, 16, 32, 64]:
            Q = compute_Q(N, a_b)
            print(f"a/b: {a_b}  N: {N}  Q: {Q}")
        print()


if __name__ == "__main__":
    main()
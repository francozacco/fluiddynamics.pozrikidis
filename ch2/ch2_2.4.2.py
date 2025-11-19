import math
import matplotlib.pyplot as plt
import numpy as np


def compute_eigenvalues(M):
    """Equations seem off because even for a simple matrix, we can't compute it.
    """
    Mxx, Myy, Mzz = M[0][0], M[1][1], M[2][2]
    Myz, Mzy = M[1][2], M[2][1]
    Mxz, Mzx = M[0][2], M[2][0]
    Mxy, Myx = M[0][1], M[1][0]
    
    a = -(Mxx + Myy + Mzz)
    b = ((Myy*Mzz) - (Myz*Mzy)) + ((Mxx*Mzz) - (Mxz*Mzx)) + ((Mxx*Myy) - (Mxy*Myx))
    c = (
        (Mxx * Myy * Mzz) + (Mxy * Myz * Mzx) + (Mxz * Myx * Mzy)
        - (Mzx * Myy * Mxz) - (Mxy * Myx * Mzz) - (Mxx * Myz * Mzy)
    )

    p = b - ((1/3) * (a**2))
    q = c + ((2/27) * (a**3)) - ((1/3) * a * b)
    d = 2 * math.sqrt((1/3) * abs(p))

    arg = (-1/2) * (q / (((1/3) * abs(p))**(3/2)))
    x = np.acos(arg)
    
    lambda1 = (-a/3) + (d * math.cos(x/3))
    lambda2 = (-a/3) - (d * math.cos((x + math.pi)/3))
    lambda3 = (-a/3) - (d * math.cos((x - math.pi)/3))

    return lambda1, lambda2, lambda3

def main():
    M = np.array([[1, 0, 0],[0, -2, 0],[0, 0, 4]])
    lambdas = compute_eigenvalues(M)


if __name__ == "__main__":
    main()
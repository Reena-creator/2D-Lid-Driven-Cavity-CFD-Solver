import numpy as np
import matplotlib.pyplot as plt


ghia_y = np.array([
    1.0000, 0.9766, 0.9688, 0.9609,
    0.9531, 0.8516, 0.7344, 0.6172,
    0.5000, 0.4531, 0.2813, 0.1719,
    0.1016, 0.0703, 0.0625, 0.0547,
    0.0000
])

ghia_u = np.array([
    1.0000, 0.8412, 0.7887, 0.7372,
    0.6872, 0.2315, 0.0033, -0.1364,
    -0.2058, -0.2109, -0.1566, -0.1015,
    -0.0643, -0.0478, -0.0419, -0.0372,
    0.0000
])


def plot_validation(u, nx, ny, Re):

    x_center = nx // 2

    u_center = u[:, x_center]

    y_pos = np.linspace(0, 1, ny)

    plt.figure(figsize=(8,6))

    plt.plot(
        u_center,
        y_pos,
        linewidth=2,
        label="CFD Solver"
    )

    plt.plot(
        ghia_u,
        ghia_y,
        "ro",
        label="Ghia et al."
    )

    plt.xlabel("u velocity")
    plt.ylabel("y")

    plt.title(f"Centerline Validation (Re = {Re})")

    plt.grid(True)
    plt.legend()

    plt.show()
import numpy as np
from parameters import *
from grid import X, Y
from solver import cavity_flow
from visualization import (
    plot_pressure,
    plot_velocity,
    plot_quiver,
    plot_stream,
    plot_residual
)
from validation import plot_validation

# INITIALIZE FIELDS
u = np.zeros((ny, nx))
v = np.zeros((ny, nx))
p = np.zeros((ny, nx))
b = np.zeros((ny, nx))

# RUN SOLVER
u,v,p, residuals = cavity_flow(nt,u, v, dt, dx, dy, p, rho, nu)

print("p min =", np.min(p))
print("p max =", np.max(p))
print("p mean =", np.mean(p))


# VISUALIZATION
plot_pressure(X, Y, p, Re)
plot_velocity(X, Y, u, v, Re)
plot_quiver(X, Y, u, v, Re)
plot_stream(X, Y, u, v, Re)
plot_residual(residuals, Re)

# VALIDATION
plot_validation(u, nx, ny, Re)
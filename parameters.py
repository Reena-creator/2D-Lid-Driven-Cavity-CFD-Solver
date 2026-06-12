import numpy as np
import matplotlib.pyplot as plt

nx = 41
ny = 41

nt = 500
nit = 100

Lx = 1.0
Ly = 1.0

dx = Lx/(nx-1)
dy = Ly/(ny-1)

rho = 1.0
U = 1.0
L = 1.0

Re = 100

nu = U*L/Re

dt = 0.001
residuals = []

# u = np.zeros((ny, nx))
# v = np.zeros((ny, nx))
# p = np.zeros((ny, nx))
# b = np.zeros((ny, nx))
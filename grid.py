import numpy as np
from parameters import *

x = np.linspace(0, Lx, nx)
y = np.linspace(0, Ly, ny)

X,Y = np.meshgrid(x,y)
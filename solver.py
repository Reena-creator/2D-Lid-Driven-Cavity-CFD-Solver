import numpy as np
from parameters import *
from grid import *
from pressure import *

# residuals = []
def cavity_flow(nt, u, v, dt, dx, dy, p, rho, nu):
    un = np.empty_like(u)
    vn = np.empty_like(v)

    b = np.zeros_like(p)

    for n in range(nt):
        un = u.copy()
        vn = v.copy()

        b = build_b(b, rho, dt, u, v, dx, dy)

        p = pressure_poisson(p, dx, dy, b)

        u[1:-1, 1:-1] = (
            un[1:-1, 1:-1]
            -
            un[1:-1, 1:-1]*dt/dx
            *(un[1:-1, 1:-1] - un[1:-1, :-2])
            -
            vn[1:-1, 1:-1]*dt/dy
            *(un[1:-1, 1:-1] - un[:-2, 1:-1])
            -
            dt/(2*rho*dx)
            *(p[1:-1, 2:] - p[1:-1, :-2])
            +
            nu*(
                dt/dx**2
                *(un[1:-1, 2:] - 2*un[1:-1, 1:-1] + un[1:-1, :-2])
                +
                dt/dy**2
                *(un[2:, 1:-1] - 2*un[1:-1, 1:-1] + un[:-2, 1:-1])
            )
        )

        v[1:-1, 1:-1] = (
            vn[1:-1, 1:-1] 
            -
            un[1:-1, 1:-1]*dt/dx
            *(vn[1:-1, 1:-1] - vn[1:-1, :-2])
            -
            vn[1:-1, 1:-1]*dt/dy
            *(vn[1:-1, 1:-1] - vn[:-2, 1:-1])
            -
            dt/(2*rho*dy)
            *(p[2:, 1:-1] - p[:-2, 1:-1])
            +
            nu*(
                dt/dx**2
                *(vn[1:-1, 2:] - 2*vn[1:-1, 1:-1] + vn[1:-1, :-2])
                +
                dt/dy**2
                *(vn[2:, 1:-1] - 2*vn[1:-1, 1:-1] + vn[:-2, 1:-1])
            )
        )
        
        # BCs
        u[0, :] = 0
        u[-1, :] = 1
        u[:, 0] = 0
        u[:, -1] = 0

        v[0, :] = 0
        v[-1, :] = 0
        v[:, 0] = 0
        v[:, -1] = 0

        residual = np.max(np.abs(u-un)) + np.max(np.abs(v-vn))
        residuals.append(residual)

    return u,v,p,residuals
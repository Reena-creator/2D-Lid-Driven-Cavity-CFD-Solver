# 2D Lid-Driven Cavity CFD Solver

A Python implementation of the 2D incompressible lid-driven cavity problem using the Finite Difference Method (FDM) and the Projection Method.

## Features

- Finite Difference Method (FDM)
- Projection Method for incompressible Navier-Stokes equations
- Pressure Poisson Equation solver
- Pressure contour visualization
- Velocity magnitude contour
- Quiver plot
- Streamline visualization
- Residual history plot
- Reynolds number parameterization
- Ghia et al. benchmark validation
- Modular project structure

## Project Structure

```
main.py
parameters.py
grid.py
pressure.py
solver.py
visualization.py
validation.py
```

## Technologies

- Python
- NumPy
- Matplotlib

## Results

The solver generates:

- Pressure contours
- Velocity magnitude contours
- Velocity vector fields
- Streamlines
- Residual convergence plots
- Validation against Ghia et al. benchmark

## Future Improvements

- Adaptive Mesh Refinement (AMR)
- GPU acceleration
- Finite Volume Method implementation
- Spacecraft plume simulation

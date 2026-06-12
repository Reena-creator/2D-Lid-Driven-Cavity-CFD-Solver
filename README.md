# 🚀 2D Lid-Driven Cavity CFD Solver

> **A modular Python implementation of the 2D incompressible Lid-Driven Cavity problem using the Finite Difference Method (FDM) and the Projection Method.**

---

## 🌟 Overview

This project numerically solves the classical **2D Lid-Driven Cavity Flow** problem using the **incompressible Navier–Stokes equations**. The solver employs the **Projection Method** for pressure-velocity coupling and visualizes the resulting flow field through multiple post-processing techniques.

---

## ✨ Features

- 🔹 Finite Difference Method (FDM)
- 🔹 Projection Method for Incompressible Navier–Stokes Equations
- 🔹 Pressure Poisson Equation Solver
- 🔹 Pressure Contour Visualization
- 🔹 Velocity Magnitude Contour
- 🔹 Velocity Vector (Quiver) Plot
- 🔹 Streamline Visualization
- 🔹 Residual Convergence History
- 🔹 Reynolds Number Parameterization
- 🔹 Ghia et al. Benchmark Validation
- 🔹 Modular Python Code Structure

---

## 📂 Project Structure

```
📦 CFD-LidDrivenCavity
│
├── 📄 main.py
├── 📄 parameters.py
├── 📄 grid.py
├── 📄 pressure.py
├── 📄 solver.py
├── 📄 visualization.py
├── 📄 validation.py
├── 📄 README.md
├── 📄 requirements.txt
└── 📁 results/
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| 🐍 Python | Core Programming |
| 🔢 NumPy | Numerical Computing |
| 📊 Matplotlib | Scientific Visualization |

---

## 📊 Results

### 🌊 Pressure Contour

![Pressure](results/pressure_contour.png)

---

### ⚡ Velocity Magnitude

![Velocity](results/velocity_contour.png)

---

### 🌀 Streamlines

![Streamlines](results/streamlines.png)

---

### 📈 Ghia et al. Benchmark Validation

![Validation](results/ghia_validation.png)

---

## 🎯 Numerical Highlights

- ✅ Second-order Finite Difference Discretization
- ✅ Pressure Poisson Equation Solver
- ✅ Projection Method for Pressure-Velocity Coupling
- ✅ Incompressible Navier–Stokes Solver
- ✅ Reynolds Number Studies
- ✅ Residual Convergence Monitoring
- ✅ Validation against Ghia et al. Benchmark

---

## 🚀 Future Scope

- 🔸 Adaptive Mesh Refinement (AMR)
- 🔸 GPU Acceleration (CuPy)
- 🔸 Finite Volume Method (FVM)
- 🔸 Spacecraft / Rocket Plume Simulation
- 🔸 Interactive CFD Visualization Dashboard

---

## 📚 Learning Outcomes

This project strengthened my understanding of:

- Computational Fluid Dynamics (CFD)
- Finite Difference Method (FDM)
- Navier–Stokes Equations
- Pressure-Velocity Coupling
- Numerical PDE Solvers
- Scientific Computing with Python
- Data Visualization

---

## ⭐ Repository Goal

This repository is part of my journey in learning **Computational Fluid Dynamics (CFD)** and implementing numerical methods from scratch using Python.

---

<div align="center">

### 🚀 Happy Coding • Happy Simulating • Keep Exploring 🌌

⭐ If you find this project interesting, consider giving it a star!

</div>

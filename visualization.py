import numpy as np
import matplotlib.pyplot as plt

def plot_pressure(X, Y, p, Re):
    plt.figure(figsize=(8,6))
    plt.contourf(X,Y,p,levels=60,cmap='viridis')
    # plt.contour(X,Y,p,levels=20, colors="black", linewidths=0.4)
    plt.colorbar(label='Pressure')
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(f"Pressure Contour (Re = {Re})")
    plt.show()

# VELOCITY MAGNITUDE CONTOUR
def plot_velocity(X, Y, u, v, Re): 
    velocity = np.sqrt(u**2 + v**2)
    plt.figure(figsize=(8,6))
    plt.contourf(X,Y, velocity, 20, cmap='jet')
    plt.colorbar(label='Velocity Magnitude')
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Velocity Magnitude (Re = {Re})")
    plt.show()

# QUIVER PLOT
def plot_quiver(X, Y, u, v, Re):
    velocity = np.sqrt(u**2 + v**2)
    plt.figure(figsize=(8,6))
    plt.contourf(X,Y, velocity, levels=20, cmap='jet')
    plt.colorbar(label='Velocity Magnitude')
    plt.quiver(X,Y,u,v,color='white',scale=15)
    # plt.quiver(X[::2, ::2],Y[::2, ::2],u[::2, ::2],v[::2, ::2],color='white',scale=15)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Velocity Vectors (Re = {Re})")
    plt.show()

# STREAMLINE PLOT
def plot_stream(X, Y, u, v, Re):
    plt.figure(figsize=(8,6))
    plt.streamplot(X, Y, u, v, density=2, color="black")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Streamlines (Re = {Re})")
    plt.show()

# RESIDUAL HISTORY
def plot_residual(residuals, Re):
    plt.figure(figsize=(8,6))
    plt.plot(residuals)
    plt.yscale('log')
    plt.xlabel("Iteration")
    plt.ylabel("Residual(log scale)")
    plt.title(f"Residual History (Re = {Re})")
    plt.grid(True)
    plt.show()
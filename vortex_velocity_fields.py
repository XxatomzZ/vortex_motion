'''
Code to plot velocity fields of N vortices, presented as a quiver plot

This is useful to identify the flow direction when multiple vortices are 
present, however for large N plots may become too 'noisy'
'''

import matplotlib.pyplot as plt
import numpy as np

# set up meshgrid
x = np.linspace(-4, 4, 10)
y = np.linspace(-4, 4, 10)
X, Y = np.meshgrid(x, y)

# initialize coordinates of N vortices and their circulations
N = 2                               # no. vortices
x0 = [-2, 2]              # initial x-coords
y0 = [0, 0]              # initial y-coords
k = [1, -1]               # initial circulations

# find velocity values for each vortex
U = 0
V = 0
for n in range(N):
    U += -(k[n] / 2*np.pi) * (Y - y0[n]) / ((X - x0[n])**2 + (Y - y0[n])**2)
    V += (k[n] / 2*np.pi) * (X - x0[n]) / ((X - x0[n])**2 + (Y - y0[n])**2)

## plotting logic ##
# plotting initial location of vortices
plt.scatter(-2, 0, color = 'firebrick')
plt.scatter(2, 0, color = 'skyblue')
# plotting velocity vectors
plt.quiver(X, Y, U, V, scale=30, angles='xy')
plt.xlabel('x')
plt.ylabel('y')
plt.legend(['k = -1', 'k = 1'])
plt.title('Vortex Anti-vortex Lattice')
plt.show()

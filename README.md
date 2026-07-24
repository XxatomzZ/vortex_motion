Simulation for 2D vortex interactions, completed as an individual extension of my group project on vortex point dynamics.
Also attached is the 2D velocity field code I wrote for my project.  

The code takes in initial positions and circulations of x vortices (for now I simulate the movement of x=4 vortices), with locations ([0.3, 0.5], [0.7, 0.5], [0.5, 0.7], [0.5, 0.3]) and respective circulations (1, -1, 1, -1). The model then simulates their interactions and movement for a time t=dt*steps (here t=10), simulating annihilation or spread. The results are output as an mp4 file, showing an animation of their movement over this time period. 

Vortex movement is determined by the Helmholtz Point-vortex Equations:
$$
d/dt(x_i) = - \sum_{j=1}^N ((k_j(y_i-y_j))/(2\{pi}[(x_i-x_j)^2+(y_i-y_j)^2]))
$$
\
$$
d/dt(y_i) = \sum_{j=1}^N ((k_j(x_i-x_j))/(2\{pi}[(x_i-x_j)^2+(y_i-y_j)^2]))
$$
where $(x_i, y_i)$ and $(x_j, y_j)$ are the positions of vortices i and j, and $k_j$ is the circulation of vortex j. 
\
These equations determine the movement of vortex i, as a result of its interactions with all other vortices (N is the total number of vortices in the system). 

An example output showing the behaviour of 4 vortices (2 vortices and 2 anti-vortices) and their resultant paths in an mp4 file. 

--------------------------------------------------------------------------

Note:
I have included the vortex velocity field programme, which takes an input of initial positions and circulations of N vortices, before showing a velocity field for the flow. This code was produced individually, and two example outputs can be found for a vortex-anti pair and a 2x2 vortex-anti lattice in the form of png. 
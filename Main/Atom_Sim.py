#------------------------------------------------------------------Atom Simulation-----------------------------------------------------------------------

#-----Libraries-----

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#-----Creation Particles-----

class Particle:
    def __init__ (self, m,a,v,r,q,R):
        self.m = m                                     #Particle Mass
        self.a = np.array(a,dtype=float)               #Particle Acceleration Vector
        self.v = np.array(v,dtype=float)               #Particle Velocity Vector
        self.r = np.array(r,dtype=float)               #Particle Position Vector
        self.q = q                                     #Particle Charge
        self.R = R                                     #Particle Radius

    def update_acceleration(self):
        self.a = (((self.q* q_p)/(4*np.pi*self.m*eps_0))*(self.r/(np.sqrt(np.dot(self.r,self.r))**3)))

    def update_velocity(self, dt):
        self.v = self.v + dt*self.a 

    def update_position(self, dt):
        self.r = self.r + dt*self.v

#-----Creation Circular Buffer-----

class CircularBuffer:
    def __init__(self,size):
        self.size = size
        self.buffer = [None]*size
        self.start = 0
        self.count = 0

    def append(self,item):
        self.buffer[(self.start + self.count)%self.size] = item
        if self.buffer == self.size:
            self.start = (self.start + 1) % self.size
        else:
            self.count += 1

    def get(self):
        return [self.buffer[(self.start + i) % self.size] for i in range(self.count)]

#-----Hydrogen-----

#---Relevant values---

#--Constants--

eps_0 = 8.8541878188e-12       #F*m^-1 (F = Farad)
r_n = 5.29177210544e-11        #m, Orbital Radius at n=1
q_e = -1.602176634e-19         #C
q_p = 1.602176634e-19          #C
m_e = 9.1093837139e-31         #kg
m_p = 1.67262192595e-27        #kg
R_e = 2.81794e-15              #m, Charge Electron radius
R_p = 8.406e-16                #m, Charge Proton radius

#--Start Values--
v_y_0 = np.sqrt((np.abs(q_e*q_p))/(4*np.pi*eps_0*r_n*m_e))
v_x_0 = 0
r_y_0 = 0
r_x_0 = r_n
a_y_0 = 0
a_x_0 = ((q_e*q_p)/(4*np.pi*m_e*eps_0*(r_n)**2))

#--Orbital Period--

#We can determine the orbital period in order to find an appropiate dt

T = (2*np.pi*r_n)/v_y_0

N = 125                         #125 Steps per orbit

dt = T/N

#-----Simulation-----

#--Parameters--

Electron = Particle(m=m_e, a = [a_x_0,a_y_0], v=[v_x_0,v_y_0], r=[r_x_0,r_y_0], q=q_e, R=R_e)
Proton = Particle(m=m_p, a=[0,0], v=[0,0], r=[0,0], q=q_p, R=R_p)

position_tracking_x = CircularBuffer(size=N)
position_tracking_y = CircularBuffer(size=N)

#--Creating Figure--

plt.style.use('dark_background')

fig, ax = plt.subplots()

ax.set_xlim(-1.5*r_n,1.5*r_n)
ax.set_ylim(-1.5*r_n,1.5*r_n)
ax.set_aspect('equal')
ax.set_title('Atom Simulation')
ax.set_xlabel('x-position (m)')
ax.set_ylabel('y-position (m)')
track_line_elc, = ax.plot([],[], 'b--', linewidth=1)

#--Particle on Graph--

prt, = ax.plot([], [], 'ro', markersize = 8)
elc, = ax.plot([], [], 'bo', markersize = 4)

#--Initializing Function--

def init():
    prt.set_data([],[])
    elc.set_data([],[])
    return prt, elc

#--Update Function for Each Frame--

def update(frame):
        Electron.update_acceleration()
        Electron.update_velocity(dt=dt)
        Electron.update_position(dt=dt)

        prt.set_data([Proton.r[0]],[Proton.r[1]])
        elc.set_data([Electron.r[0]],[Electron.r[1]])

        position_tracking_x.append([Electron.r[0]])
        position_tracking_y.append([Electron.r[1]])
        track_line_elc.set_data(position_tracking_x.get(), position_tracking_y.get())

        return prt, elc, track_line_elc

#--Create Animation--
ani = FuncAnimation(fig, update, frames=range(N), init_func=init, blit=True)
plt.show()
#------------------------------------------------------------------Atom Simulation-----------------------------------------------------------------------

#-----Libraries-----

import numpy as np


#-----Creation Particles-----

class ElectronClass:
    def __init__ (self, m_e, v_e, r_e, q_e, R_e):
        self.m = m_e                                  #Electron Mass
        self.v = np.array(v_e, dtype=float)           #Velocity Vector
        self.r = np.array(r_e, dtype=float)           #Position Vector
        self.q = q_e                                  #Particle Charge
        self.R = R_e                                  #Radius of the Particle

class ProtonClass:
    def __init__(self,m_p,v_p,r_p,q_p,R_p):
        self.m = m_p
        self.v = np.array(v_p, dtype=float)
        self.r = np.array(r_p, dtype=float)
        self.q = q_p
        self.r = R_p

class NeutronClass:                                   #Neutrons have no charge
    def __init__(self,m_n,v_n,r_n,R_n):
        self.m = m_n
        self.v = np.array(v_n, dtype=float)
        self.r = np.array(r_n, dtype=float)
        self.R = R_n

#-----Hydrogen-----

#----Forces----

#We are under the assumption that the electron orbits the nucleus in a circular path.

#---Relevant values---

eps_0 = 8.8541878188*(10**-12) #F*m^-1 (F = Farad)
r_n = 5.29177210544*(10**-11)  #m, Orbital Radius at n=1
q_e = -1.602176634*(10**-19)   #C
q_p = 1.602176634*(10**-19)    #C

#--Defining direction vector r_n--

ft_const = 0.0072973525643 #fine-structure constant
c = 3*(10**8)              #ms^-1, speed of light in vacuum 

omg_n = (ft_const*c)/r_n   #rad s^-1, Angular velocity of electron

period_n = (2*np.pi)/omg_n

def r_n_hat(t):
    return (np.cos(omg_n*t)*np.array([1,0])) + (np.sin(omg_n*t)*np.array([0,1]))

#The attractive (and primary) force between an electron and proton is the coulomb force.

F_c = (q_e*q_p)/(4*np.pi*eps_0)*(/(r_12)**2)

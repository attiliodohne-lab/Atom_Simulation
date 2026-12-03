#------------------------------------------------------------------Atom Simulation-----------------------------------------------------------------------

#Libraries

import numpy as np


#Creation Particle

class ParticleClass:
    def __init__ (self, m, v, r, q, R):
        self.m = m                                  #Particle Mass
        self.v = np.array(v, dtype=float)           #Particle Velocity Vector
        self.r = np.array(r, dtype=float)           #Position Vector
        self.q = np.array(q, dtype=float)           #Particle Charge
        self.R = R                                  #Radius of the Particle


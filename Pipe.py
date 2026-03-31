#region imports
import math
import numpy as np
from scipy.optimize import fsolve
from Fluid import Fluid
#endregion

# region class definitions
class Pipe():
    #region constructor
    def __init__(self, Start='A', End='B', L=100, D=200, r=0.00025, fluid=Fluid()):
        '''
        Defines a generic pipe with orientation from lowest letter to highest, alphabetically.
        :param Start: the start node (string)
        :param End: the end node (string)
        :param L: the pipe length in m (float)
        :param D: the pipe diameter in mm (float)
        :param r: the pipe roughness in m
        :param fluid: a Fluid object (typically water)
        '''
        #region attributes
        self.startNode = min(Start, End)
        self.endNode = max(Start, End)
        self.length = L
        self.r = r
        self.fluid = fluid

        self.d = D / 1000.0
        self.relrough = self.r / self.d
        self.A = math.pi / 4.0 * self.d ** 2

        # use m^3/s throughout
        self.Q = 0.01
        self.vel = self.V()
        self.reynolds = self.Re()
        #endregion
    #endregion

    #region methods
    def V(self):
        '''
        Calculate average velocity in the pipe for volumetric flow self.Q
        :return: the average velocity in m/s
        '''
        self.vel = self.Q / self.A
        return self.vel

    def Re(self):
        '''
        Calculate the Reynolds number under current conditions.
        :return: Reynolds number
        '''
        self.reynolds = self.fluid.rho * abs(self.V()) * self.d / self.fluid.mu
        return self.reynolds

    def FrictionFactor(self):
        """
        Calculates Darcy friction factor for laminar, turbulent, or transitional flow.
        """
        Re = self.Re()
        rr = self.relrough

        if Re < 1e-12:
            return 0.0

        def CB():
            cb = lambda f: 1 / (f ** 0.5) + 2.0 * np.log10(rr / 3.7 + 2.51 / (Re * f ** 0.5))
            result = fsolve(cb, 0.01)
            return float(result[0])

        def lam():
            return 64.0 / Re

        if Re >= 4000:
            return CB()
        if Re <= 2000:
            return lam()

        # deterministic interpolation in transition region so fsolve stays stable
        CBff = CB()
        Lamff = lam()
        ff = Lamff + ((Re - 2000) / (4000 - 2000)) * (CBff - Lamff)
        return ff

    def frictionHeadLoss(self):
        '''
        Darcy-Weisbach head loss in meters of fluid.
        '''
        g = 9.81
        ff = self.FrictionFactor()
        hl = ff * (self.length / self.d) * (self.vel ** 2) / (2 * g)
        return hl

    def getFlowHeadLoss(self, s):
        '''
        Calculate the signed head loss for the pipe.
        :param s: the node I'm starting with in a traversal of the pipe
        :return: signed head loss through the pipe in m of fluid
        '''
        nTraverse = 1 if s == self.startNode else -1
        nFlow = 1 if self.Q >= 0 else -1
        return nTraverse * nFlow * self.frictionHeadLoss()

    def Name(self):
        return self.startNode + '-' + self.endNode

    def oContainsNode(self, node):
        return self.startNode == node or self.endNode == node

    def printPipeFlowRate(self):
        print('The flow in segment {} is {:0.4f} m^3/s'.format(self.Name(), self.Q))

    def getFlowIntoNode(self, n):
        '''
        determines the flow rate into node n
        :param n: node name
        :return: +/-Q
        '''
        if n == self.startNode:
            return -self.Q
        return self.Q
    #endregion
#endregion
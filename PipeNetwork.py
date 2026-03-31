#region imports
from scipy.optimize import fsolve
import numpy as np
from Fluid import Fluid
from Node import Node
#endregion

# region class definitions
class PipeNetwork():
    #region constructor
    def __init__(self, Pipes=None, Loops=None, Nodes=None, fluid=Fluid()):
        '''
        The pipe network is built from pipe, node, loop, and fluid objects.
        '''
        if Pipes is None:
            Pipes = []
        if Loops is None:
            Loops = []
        if Nodes is None:
            Nodes = []

        #region attributes
        self.loops = Loops
        self.nodes = Nodes
        self.Fluid = fluid
        self.pipes = Pipes
        #endregion
    #endregion

    #region methods
    def findFlowRates(self):
        '''
        Analyze the pipe network and find the flow rates in each pipe.
        '''
        N = len(self.nodes) + len(self.loops)

        # 11 unknowns because of the degenerate node equation setup in the starter
        Q0 = np.full(N, 0.01)

        def fn(q):
            # first 10 values correspond to the 10 pipes
            for i in range(len(self.pipes)):
                self.pipes[i].Q = q[i]

            L = self.getNodeFlowRates()
            L += self.getLoopHeadLosses()
            return L

        FR = fsolve(fn, Q0)

        for i in range(len(self.pipes)):
            self.pipes[i].Q = FR[i]

        return FR

    def getNodeFlowRates(self):
        qNet = [n.getNetFlowRate() for n in self.nodes]
        return qNet

    def getLoopHeadLosses(self):
        lhl = [l.getLoopHeadLoss() for l in self.loops]
        return lhl

    def getPipe(self, name):
        for p in self.pipes:
            if name == p.Name():
                return p

    def getNodePipes(self, node):
        l = []
        for p in self.pipes:
            if p.oContainsNode(node):
                l.append(p)
        return l

    def nodeBuilt(self, node):
        for n in self.nodes:
            if n.name == node:
                return True
        return False

    def getNode(self, name):
        for n in self.nodes:
            if n.name == name:
                return n

    def buildNodes(self):
        for p in self.pipes:
            if self.nodeBuilt(p.startNode) is False:
                self.nodes.append(Node(p.startNode, self.getNodePipes(p.startNode)))
            if self.nodeBuilt(p.endNode) is False:
                self.nodes.append(Node(p.endNode, self.getNodePipes(p.endNode)))

    def printPipeFlowRates(self):
        for p in self.pipes:
            p.printPipeFlowRate()

    def printNetNodeFlows(self):
        for n in self.nodes:
            print('net flow into node {} is {:0.6e} m^3/s'.format(n.name, n.getNetFlowRate()))

    def printLoopHeadLoss(self):
        for l in self.loops:
            print('head loss for loop {} is {:0.6e} m'.format(l.name, l.getLoopHeadLoss()))
    #endregion
# endregion
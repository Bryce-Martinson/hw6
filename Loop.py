# region class definitions
class Loop():
    #region constructor
    def __init__(self, Name='A', Pipes=None):
        '''
        Defines a loop in a pipe network.
        '''
        if Pipes is None:
            Pipes = []

        #region attributes
        self.name = Name
        self.pipes = Pipes
        #endregion
    #endregion

    #region methods
    def getLoopHeadLoss(self):
        '''
        Calculates the net head loss as I traverse around the loop, in m of fluid.
        :return:
        '''
        deltaP = 0
        startNode = self.pipes[0].startNode
        for p in self.pipes:
            phl = p.getFlowHeadLoss(startNode)
            deltaP += phl
            startNode = p.endNode if startNode != p.endNode else p.startNode
        return deltaP
    #endregion
#endregion
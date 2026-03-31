#region class definitions
class Node():
    #region constructor
    def __init__(self, Name='a', Pipes=None, ExtFlow=0):
        '''
        A node in a pipe network.
        :param Name: name of the node
        :param Pipes: a list/array of pipes connected to this node
        :param ExtFlow: any external flow into (+) or out (-) of this node in m^3/s
        '''
        if Pipes is None:
            Pipes = []

        #region attributes
        self.name = Name
        self.pipes = Pipes
        self.extFlow = ExtFlow
        #endregion
    #endregion

    #region methods
    def getNetFlowRate(self):
        '''
        Calculates the net flow rate into this node in m^3/s
        :return: the net flow rate into this node
        '''
        Qtot = self.extFlow
        for p in self.pipes:
            Qtot += p.getFlowIntoNode(self.name)
        return Qtot
    #endregion
#endregion
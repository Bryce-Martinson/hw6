# region imports
from Fluid import Fluid
from Pipe import Pipe
from Loop import Loop
from PipeNetwork import PipeNetwork
# endregion

# region function definitions
def main():
    '''
    This program analyzes flows in a given pipe network based on the following:
    1. The pipe segments are named by their endpoint node names: e.g., a-b, b-e, etc.
    2. Flow from the lower letter to the higher letter of a pipe is considered positive.
    3. Pressure decreases in the direction of flow through a pipe.
    4. At each node in the pipe network, mass is conserved.
    5. For any loop in the pipe network, the pressure loss is zero.
    '''
    # water properties from the assignment
    water = Fluid(mu=0.00089, rho=1000)
    roughness = 0.00025  # m

    # instantiate pipe network
    PN = PipeNetwork(fluid=water)

    # add pipe objects
    PN.pipes.append(Pipe('a', 'b', 250, 300, roughness, water))
    PN.pipes.append(Pipe('a', 'c', 100, 200, roughness, water))
    PN.pipes.append(Pipe('b', 'e', 100, 200, roughness, water))
    PN.pipes.append(Pipe('c', 'd', 125, 200, roughness, water))
    PN.pipes.append(Pipe('c', 'f', 100, 150, roughness, water))
    PN.pipes.append(Pipe('d', 'e', 125, 200, roughness, water))
    PN.pipes.append(Pipe('d', 'g', 100, 150, roughness, water))
    PN.pipes.append(Pipe('e', 'h', 100, 150, roughness, water))
    PN.pipes.append(Pipe('f', 'g', 125, 250, roughness, water))
    PN.pipes.append(Pipe('g', 'h', 125, 250, roughness, water))

    # build nodes automatically
    PN.buildNodes()

    # external flows converted to m^3/s
    PN.getNode('a').extFlow = 0.060
    PN.getNode('d').extFlow = -0.030
    PN.getNode('f').extFlow = -0.015
    PN.getNode('h').extFlow = -0.015

    # add loops
    PN.loops.append(Loop('A', [
        PN.getPipe('a-b'),
        PN.getPipe('b-e'),
        PN.getPipe('d-e'),
        PN.getPipe('c-d'),
        PN.getPipe('a-c')
    ]))

    PN.loops.append(Loop('B', [
        PN.getPipe('c-d'),
        PN.getPipe('d-g'),
        PN.getPipe('f-g'),
        PN.getPipe('c-f')
    ]))

    PN.loops.append(Loop('C', [
        PN.getPipe('d-e'),
        PN.getPipe('e-h'),
        PN.getPipe('g-h'),
        PN.getPipe('d-g')
    ]))

    # solve
    PN.findFlowRates()

    # output
    PN.printPipeFlowRates()
    print()
    print('Check node flows:')
    PN.printNetNodeFlows()
    print()
    print('Check loop head loss:')
    PN.printLoopHeadLoss()

# endregion

# region function calls
if __name__ == "__main__":
    main()
# endregion

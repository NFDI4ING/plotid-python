# -*- coding: utf-8 -*-

import warnings
import CreateID
from fcn_help.FST_colors import Colors
import matplotlib.pyplot as plt
#plt.style.use('./fcn_help/FST.mplstyle')


def TagPlot_matplotlib(figs, prefix, method):
    """
    Adds IDs to figures with matplotlib.

    The ID is placed visual on the figure window and
    as Tag (Property of figure).
    TagPlot can tag multiple figures at once
    """
    # isinstance(figs, t) # Check if figure input is valid

    location = 'nothing'

    # TODO: Implement backwards combatibility with if-clauses
    match location:
        case 'north':
            rotation = 0
            position = (0.35, 0.975)
        case 'east':
            rotation = 90
            position = (0.975, 0.35)
        case 'south':
            rotation = 0
            position = (0.35, 0.015)
        case 'west':
            rotation = 90
            position = (0.025, 0.35)
        case 'southeast':
            rotation = 0
            position = (0.75, 0.015)
        case 'custom':
            # TODO: Get rotation and position from user input & check if valid
            rotation = 0
            position = (0.5, 0.5)
        case _:
            warnings.warn(f'Location "{location}" is not a defined location,'
                          ' TagPlot uses location "east" instead.')
            rotation = 90
            position = (0.975, 0.35)

    fontsize = 'small'
    color = 'grey'

    # Loop to create and position the IDs
    for i in range(len(figs)):

        ID = CreateID.CreateID(method)
        # ID = prefix + '_' +'Test'+str(i)
        ID = prefix + '_' + str(ID)
        # print(ID)
        fig = figs[i]
        # print(type(fig))
        plt.figure(fig.number)
        plt.figtext(x=position[0], y=position[1], s=ID, ha='left', wrap=True,
                    rotation=rotation, fontsize=fontsize, color=color)
        fig.tight_layout()
        # plt.draw()

    return(figs, ID)

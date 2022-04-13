# -*- coding: utf-8 -*-

import warnings
import CreateID
from fcn_help.FST_colors import Colors
import matplotlib.pyplot as plt
import matplotlib
#plt.style.use('./fcn_help/FST.mplstyle')


def TagPlot_matplotlib(figs, prefix, method):
    """
    Adds IDs to figures with matplotlib.

    The ID is placed visual on the figure window and
    as Tag (Property of figure).
    TagPlot can tag multiple figures at once
    """

    # Check if figs is a valid figure or a list of valid figures
    if isinstance(figs, matplotlib.figure.Figure):
        pass
    elif isinstance(figs, list):
        for i in range(len(figs)):
            if isinstance(figs[i], matplotlib.figure.Figure):
                pass
    else:
        raise TypeError('Figure is not a valid matplotlib-figure.')

    location = 'east'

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
    # TODO: loop fails, when only one figure is given
    for fig in figs:

        ID = CreateID.CreateID(method)
        ID = prefix + '_' + str(ID)
        plt.figure(fig.number)
        plt.figtext(x=position[0], y=position[1], s=ID, ha='left', wrap=True,
                    rotation=rotation, fontsize=fontsize, color=color)
        fig.tight_layout()
        # plt.draw()
        # TODO: Return all IDs, not only the last one
    return(figs, ID)

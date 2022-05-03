# -*- coding: utf-8 -*-

import CreateID
# from fcn_help.FST_colors import Colors
import matplotlib.pyplot as plt
import matplotlib
# plt.style.use('./fcn_help/FST.mplstyle')


def TagPlot_matplotlib(figs, prefix, method, rotation, position):
    """
    Add IDs to figures with matplotlib.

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

    FONTSIZE = 'small'
    COLOR = 'grey'
    IDs = []

    # Loop to create and position the IDs
    for fig in figs:
        ID = CreateID.CreateID(method)
        ID = prefix + str(ID)
        IDs.append(ID)
        plt.figure(fig.number)
        plt.figtext(x=position[0], y=position[1], s=ID, ha='left', wrap=True,
                    rotation=rotation, fontsize=FONTSIZE, color=COLOR)
        fig.tight_layout()
    return [figs, IDs]

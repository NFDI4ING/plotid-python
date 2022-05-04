# -*- coding: utf-8 -*-

# from fcn_help.FST_colors import Colors
import matplotlib
import matplotlib.pyplot as plt
import create_id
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
        for figure in figs:
            if isinstance(figure, matplotlib.figure.Figure):
                pass
    else:
        raise TypeError('Figure is not a valid matplotlib-figure.')

    fontsize = 'small'
    color = 'grey'
    IDs = []

    # Loop to create and position the IDs
    for fig in figs:

        ID = create_id.create_id(method)
        ID = prefix + str(ID)
        IDs.append(ID)

        plt.figure(fig.number)
        plt.figtext(x=position[0], y=position[1], s=ID, ha='left', wrap=True,
                    rotation=rotation, fontsize=fontsize, color=color)
        fig.tight_layout()
    return [figs, IDs]

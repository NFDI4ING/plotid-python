# -*- coding: utf-8 -*-
"""
Tag your matplotlib plot with an ID.

Functions:
    tagplot_matplotlib(PlotOptions instance) -> list
"""

import matplotlib
import matplotlib.pyplot as plt
from plotid.create_id import create_id
from plotid.plotoptions import PlotOptions


def tagplot_matplotlib(plotid_object):
    """
    Add IDs to figures with matplotlib.

    The ID is placed visual on the figure window and returned as string in a
    list together with the figures.

    Parameters
    ----------
    plotid_object : instance of PlotOptions

    Returns
    -------
    list with figures and IDs
    """
    # Check if plotid_object is a valid instance of PlotOptions
    if not isinstance(plotid_object, PlotOptions):
        raise TypeError('The given options container is not an instance'
                        'of PlotOptions.')

    # Check if figs is a list of valid figures
    for figure in plotid_object.figs:
        if not isinstance(figure, matplotlib.figure.Figure):
            raise TypeError('Figure is not a valid matplotlib-figure.')

    fontsize = 'small'
    color = 'grey'
    ids_as_list = []

    # Loop to create and position the IDs
    for fig in plotid_object.figs:
        figure_id = create_id(plotid_object.id_method)
        figure_id = plotid_object.prefix + str(figure_id)
        ids_as_list.append(figure_id)

        plt.figure(fig)
        plt.figtext(x=plotid_object.position[0], y=plotid_object.position[1],
                    s=figure_id, ha='left', wrap=True,
                    rotation=plotid_object.rotation,
                    fontsize=fontsize, color=color)
        fig.tight_layout()
    return [plotid_object.figs, ids_as_list]

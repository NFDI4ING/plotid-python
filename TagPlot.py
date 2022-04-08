#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from TagPlot_matplotlib import TagPlot_matplotlib


def TagPlot(figs, prefix, engine, method=1):
    """
    Determines which plot engine should be used to tag the plots.

    After determining the engine, TagPlot calls the corresponding
    function which tags the plot.

    Parameters
    ----------
    figs : TYPE
        DESCRIPTION.
    prefix : string
        Will be added as prefix to the ID.
    engine : string
        Plot engine which should be used to tag the plot.
    method : int, optional
        Method for creating the ID. Create an ID by Unix time is referenced
        as 1, create a random ID with method=2. The default is 1.

    Raises
    ------
    RuntimeWarning
        DESCRIPTION.

    Returns
    -------
    TYPE
        DESCRIPTION.
    """
    # %% Validate inputs
    if prefix:
        pass
    else:
        raise RuntimeWarning("no prefix set")

    if figs:
        pass
    else:
        raise RuntimeWarning("no figures set")

    try:
        method = int(method)
    except ValueError:
        raise RuntimeWarning('The chosen ID method is not an integer.')

    match engine:
        case 'matplotlib' | 'pyplot':
            return TagPlot_matplotlib(figs, prefix, method)
        case _:
            raise RuntimeWarning('The plot engine "{}" is not supported.'
                                 .format(engine))

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import warnings
from tagplot_matplotlib import tagplot_matplotlib


class PlotOptions:

    def __init__(self, figs, engine, prefix='', method=1, location='east'):
        self.figs = figs
        self.engine = engine
        self.prefix = prefix
        self.method = method
        self.location = location

    def tagplot(self):
        """
        Tag your figure/plot with an ID.

        After determining the plot engine, TagPlot calls the corresponding
        function which tags the plot.

        Parameters
        ----------
        figs : list
            Figures that should be tagged.
        prefix : string
            Will be added as prefix to the ID.
        engine : string
            Plot engine which should be used to tag the plot.
        method : int, optional
            Method for creating the ID. Create an ID by Unix time is referenced
            as 1, create a random ID with method=2. The default is 1.
        location : string, optional
            Location for ID to be displayed on the plot. Default is 'east'.

        Raises
        ------
        RuntimeWarning
            DESCRIPTION.

        Returns
        -------
        list
            The resulting list contains two lists each with as many entries as
            figures were given. The first list contains the tagged figures.
            The second list contains the corresponding IDs as strings.
        """
        # %% Validate inputs
        if isinstance(self.prefix, str):
            pass
        else:
            raise TypeError("Prefix is not a string.")

        if isinstance(self.figs, list):
            pass
        else:
            raise TypeError("Figures are not a list.")

        # TODO: Rename method to more specific name (maybe id_method?).
        # TODO: Change method key from integer to (more meaningful) string.
        try:
            self.method = int(self.method)
        except ValueError:
            raise TypeError('The chosen ID method is not an integer.')

        if isinstance(self.location, str):
            pass
        else:
            raise TypeError("Location is not a string.")

        # TODO: Implement backwards combatibility with if-clauses
        match self.location:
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
                warnings.warn(f'Location "{self.location}" is not a defined '
                              'location, TagPlot uses location "east" '
                              'instead.')
                rotation = 90
                position = (0.975, 0.35)

        if self.engine in ('matplotlib', 'pyplot'):
            return tagplot_matplotlib(self.figs, self.prefix, self.method,
                                      rotation, position)
        else:
            raise ValueError(f'The plot engine "{self.engine}" '
                             'is not supported.')

    # Following code only works for python >= 3.10
            # match engine:
            #     case 'matplotlib' | 'pyplot':
            #         return TagPlot_matplotlib(figs, prefix, method)
            #     case _:
            #         raise ValueError(
            #             f'The plot engine "{engine}" is not supported.')

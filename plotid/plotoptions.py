#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contains the PlotOptions and PublishOptions class."""

import os


class PlotOptions:
    """
    Container objects which include all plot options provided by plotid.

    Methods
    -------
    __init__
    validate_input: Check if input is correct type.

    Attributes
    ----------
    figs : figure object
        Figure that will be tagged.
    prefix : str
        Prefix that is placed before the ID.
    id_method : int
        Method that decides which method is used to generate the ID.
    rotation : int
        Rotation angle for the ID.
    position : tuple
        Relative position of the ID on the plot (x,y).
    """

    def __init__(self, figs, prefix, id_method, rotation, position):

        self.figs = figs
        self.prefix = prefix
        self.id_method = id_method
        self.rotation = rotation
        self.position = position

    def validate_input(self):
        """
        Validate if input for PlotOptions is correct type.

        Raises
        ------
        TypeError
            TypeError is thrown if one of the attributes is not the correct
            type.

        Returns
        -------
        0, if all checks succeed.

        """
        # %% Validate inputs
        # Input validation for figs is done in submodules tagplot_$engine.py
        if isinstance(self.prefix, str):
            pass
        else:
            raise TypeError("Prefix is not a string.")

        if isinstance(self.id_method, str):
            pass
        else:
            raise TypeError('The chosen id_method is not a string.')

        return 0


class PublishOptions:
    """
    Container objects which include all publish options provided by plotid.

    Methods
    -------
    __init__
    validate_input: Check if input is correct type.

    Attributes
    ----------
    src_datapath : string
        Path to data that should be published.
    dst_path : string
        Path to the destination directory.
    figure : figure object
        Figure that was tagged and now should be saved as picture.
    plot_name: string
        Name for the exported plot.
    data_storage: string
        Method how the data should be stored. Available options:
            centralized: The raw data will copied only once. All other plots
                will reference this data via sym link.
            individual: The complete raw data will be copied to a folder for
                every plot, respectively. This is the default value.
    """

    def __init__(self, src_datapath, dst_path, figure, plot_name,
                 data_storage):

        self.src_datapath = src_datapath
        self.dst_path = dst_path
        self.figure = figure
        self.plot_name = plot_name
        self.data_storage = data_storage

    def validate_input(self):
        """
        Validate if input for PublishOptions is correct type.

        Raises
        ------
        FileNotFoundError
            If the path to the source or the destination directory does not
            exist.
        TypeError
            If input data if of wrong type.

        Returns
        -------
        0, if all checks succeed.

        """
        # Check if source directory exists
        if not os.path.exists(self.src_datapath):
            raise FileNotFoundError('The specified source directory '
                                    'does not exist.')

        # Check if destination directory is allowed path
        dst_path_head, dst_dirname = os.path.split(self.dst_path)
        if not os.path.exists(dst_path_head):
            raise FileNotFoundError('The specified destination directory '
                                    'does not exist.')

        # Check if plot_name is a string
        if not isinstance(self.plot_name, str):
            raise TypeError('The specified plot_name is not a string.')

        # Check if data_storage is a string
        if not isinstance(self.data_storage, str):
            raise TypeError('The specified data_storage method is not a '
                            'string.')

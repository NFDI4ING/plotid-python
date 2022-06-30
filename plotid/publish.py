#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Publish a tagged plot along the corresponding research data.

Export the tagged figure to a directory that also contains the raw data where
the plot is based on. Additionally, the script that produced the plot will be
copied to the destination directory.

Functions:
    publish(path-like, path-like, figure, string, string) -> None
"""

import os
import shutil
import sys
import warnings
from plotid.save_plot import save_plot


class PublishOptions:
    """
    Container objects which include all publish options provided by plotid.

    Methods
    -------
    __init__
    validate_input: Check if input is correct type.

    Attributes
    ----------
    src_datapath : str
        Path to data that should be published.
    dst_path : str
        Path to the destination directory.
    figure : figure object
        Figure that was tagged and now should be saved as picture.
    plot_name: str
        Name for the exported plot.
    data_storage: str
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
        self.dst_path_head, self.dst_dirname = os.path.split(self.dst_path)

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
        None.

        """
        # Check if source directory exists
        if not os.path.exists(self.src_datapath):
            raise FileNotFoundError('The specified source directory '
                                    'does not exist.')

        # Check if destination directory is allowed path
        if not os.path.exists(self.dst_path_head):
            raise FileNotFoundError('The specified destination directory '
                                    'does not exist.')

        # Check if plot_name is a string
        if not isinstance(self.plot_name, str):
            raise TypeError('The specified plot_name is not a string.')

        # Check if data_storage is a string
        if not isinstance(self.data_storage, str):
            raise TypeError('The specified data_storage method is not a '
                            'string.')

    def export(self):
        """
        Export the plot and copy specified files to the destiantion folder.

        Raises
        ------
        RuntimeError
            If user does not want to overwrite existing folder.
        ValueError
            If non-supported data_storage method is given.

        Returns
        -------
        None.

        """
        # Export plot figure to picture.
        plot_path = save_plot(self.figure, self.plot_name)

        # If dst dir already exists ask user if it should be overwritten.
        if os.path.isdir(self.dst_path):
            warnings.warn(f'Folder "{self.dst_dirname}" already exists – '
                          'plot has already been published.')
            overwrite_dir = input('Do you want to overwrite the existing'
                                  ' folder? (yes/no[default])\n')

            if overwrite_dir in ('yes', 'y'):
                shutil.rmtree(self.dst_path)
            else:
                raise RuntimeError('PlotID has finished without an export.\n'
                                   'Rerun TagPlot if you need a new ID or '
                                   'consider overwriting.')

        # Create invisible folder
        dst_path_invisible = os.path.join(self.dst_path_head,
                                          '.' + self.dst_dirname)

        # If invisible Folder exists, delete it
        # (publish was not successful before)
        if os.path.isdir(dst_path_invisible):
            shutil.rmtree(dst_path_invisible)

        match self.data_storage:
            case 'centralized':
                # Does nothing, not implemented yet
                pass
            case 'individual':
                self.individual_data_storage(dst_path_invisible, plot_path)
            case _:
                raise ValueError('The data storage method {data_storage} '
                                 'is not available.')

        # If export was successful, make the directory visible
        os.rename(dst_path_invisible, self.dst_path)
        print(f'Publish was successful.\nYour plot "{plot_path}",\nyour'
              f' data "{self.src_datapath}"\nand your script "{sys.argv[0]}"\n'
              f'were copied to {self.dst_path}\nin {self.data_storage} mode.')

    def individual_data_storage(self, destination, pic_path):
        """
        Store all the data in an individual directory.

        Parameters
        ----------
        destination : path-like
            Directory where the data should be stored.
        pic_path : path-like
            Path to the picture file that will be stored in destination.

        Returns
        -------
        None.

        """
        # Copy all files to destination directory
        print('Copying data has been started. Depending on the size of'
              ' your data this may take a while...')
        # Copy data to invisible folder
        shutil.copytree(self.src_datapath, destination)

        # Copy script that calls this function to folder
        shutil.copy2(sys.argv[0], destination)
        # Copy plot file to folder
        if os.path.isfile(pic_path):
            shutil.copy2(pic_path, destination)
            os.remove(pic_path)


def publish(src_datapath, dst_path, figure, plot_name,
            data_storage='individual'):
    """
    Save plot, data and measuring script.

    Parameters
    ----------
    src_datapath : str
        Path to data that should be published.
    dst_path : str
        Path to the destination directory.
    figure : figure object
        Figure that was tagged and now should be saved as picture.
    plot_name: str
        Name for the exported plot.
    data_storage: str
        Method how the data should be stored. Available options:
            centralized: The raw data will copied only once. All other plots
                will reference this data via sym link.
            individual: The complete raw data will be copied to a folder for
                every plot, respectively. This is the default value.

    Returns
    -------
    None.

    """
    publish_container = PublishOptions(src_datapath, dst_path, figure,
                                       plot_name, data_storage)
    publish_container.validate_input()
    publish_container.export()

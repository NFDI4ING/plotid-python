#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Publish a tagged plot along the corresponding research data.

Export the tagged figure to a directory that also contains the raw data where
the plot is based on. Additionally, the script that produced the plot will be
copied to the destination directory.

Functions:
    publish(str, str, figure, str, str) -> None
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
    src_datapaths : str or list of str
        Path(s) to data that should be published.
    dst_path : str
        Path to the destination directory.
    figure : figure object
        Figure that was tagged and now should be saved as picture.
    plot_name : str
        Name for the exported plot.
    data_storage : str
        Method how the data should be stored. Available options:
            centralized : The data files will copied only once. All other plots
                will reference this data via sym link.
            individual [default]: The complete data files will be copied to a
                separate folder for every plot.
    """

    def __init__(self, src_datapaths, dst_path, figure, plot_names,
                 data_storage='individual'):

        self.src_datapaths = src_datapaths
        self.dst_path = dst_path
        self.figure = figure
        self.plot_names = plot_names
        self.data_storage = data_storage
        self.dst_path_head, self.dst_dirname = os.path.split(self.dst_path)

        # If the second string after os.path.split is empty,
        # a trailing slash was given.
        # To get the dir name correctly, split the first string again.
        if not self.dst_dirname:
            self.dst_path_head, self.dst_dirname = os.path.split(
                self.dst_path_head)

    def validate_input(self):
        """
        Validate if input for PublishOptions is correct type.

        Raises
        ------
        FileNotFoundError
            If the path to the source or the destination directory does not
            exist.
        TypeError
            If input data is of wrong type.

        Returns
        -------
        None.

        """
        if not os.path.isfile(sys.argv[0]):
            raise FileNotFoundError('Cannot copy original python script. '
                                    'Running publish from a shell is not '
                                    'possible.')

        if isinstance(self.src_datapaths, str):
            self.src_datapaths = [self.src_datapaths]
        if isinstance(self.src_datapaths, list):
            for path in self.src_datapaths:
                if not isinstance(path, str):
                    raise TypeError(f'{path} is not a string.')
                # Check if source directory and files exist
                if not os.path.exists(path):
                    raise FileNotFoundError('The specified source directory'
                                            f'/file {path} does not exist.')
        else:
            raise TypeError('The source directory/files are neither '
                            'a string nor a list.')

        # Check if destination directory is allowed path
        if not os.path.exists(self.dst_path_head):
            raise FileNotFoundError('The specified destination directory '
                                    'does not exist.')

        # Check if plot_name is a string or a list of strings
        if isinstance(self.plot_names, str):
            self.plot_names = [self.plot_names]
        if isinstance(self.plot_names, list):
            for name in self.plot_names:
                if not isinstance(name, str):
                    raise TypeError('The list of plot_names contains an object'
                                    ' which is not a string.')
        else:
            raise TypeError('The specified plot_names is neither a string nor'
                            ' a list of strings.')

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
        plot_paths = save_plot(self.figure, self.plot_names)

        # If dst dir already exists ask user if it should be overwritten.
        if os.path.isdir(self.dst_path):
            warnings.warn(f'Folder "{self.dst_dirname}" already exists – '
                          'plot has already been published.')
            overwrite_dir = input('Do you want to overwrite the existing'
                                  ' folder? (yes/no[default])\n')

            if overwrite_dir in ('yes', 'y'):
                shutil.rmtree(self.dst_path)
            else:
                raise RuntimeError('publish has finished without an export.\n'
                                   'Rerun TagPlot if you need a new ID or '
                                   'consider overwriting.')

        # Create invisible folder
        dst_path_invisible = os.path.join(self.dst_path_head,
                                          '.' + self.dst_dirname)

        match self.data_storage:
            case 'centralized':
                self.centralized_data_storage()
            case 'individual':
                try:
                    self.individual_data_storage(dst_path_invisible,
                                                 plot_paths)
                except Exception as exc:
                    delete_dir = input('There was an error while publishing'
                                       ' the data. Should the partially copied'
                                       f' data at {dst_path_invisible} be'
                                       ' removed? (yes/no[default])\n')
                    if delete_dir in ('yes', 'y'):
                        shutil.rmtree(dst_path_invisible)
                    raise RuntimeError('Publishing was unsuccessful. '
                                       'Try re-running publish.') from exc
            case _:
                raise ValueError(f'The data storage method {self.data_storage}'
                                 ' is not available.')

        # If export was successful, make the directory visible
        os.rename(dst_path_invisible, self.dst_path)
        print(f'Publish was successful.\nYour plot(s) {plot_paths},\nyour'
              f' data {self.src_datapaths}\nand your script {sys.argv[0]}\n'
              f'were copied to {self.dst_path}\nin {self.data_storage} mode.')

    def centralized_data_storage(self):
        """
        [not implemented yet].

        Store the data only in one directory and link all others to it.

        Returns
        -------
        None.

        """
        # Does nothing, not implemented yet

    def individual_data_storage(self, destination, pic_paths):
        """
        Store all the data in an individual directory.

        Parameters
        ----------
        destination : string
            Directory where the data should be stored.
        pic_paths : list
            Paths to the picture file that will be stored in destination.

        Returns
        -------
        None.

        """
        # Copy all files to destination directory
        print('Copying data has been started. Depending on the size of'
              ' your data this may take a while...')
        os.makedirs(destination)
        # Copy data to destination folder
        for path in self.src_datapaths:
            try:
                shutil.copytree(path, destination, dirs_exist_ok=True)
            except NotADirectoryError:
                shutil.copy2(path, destination)

        # Copy script that calls this function to folder
        shutil.copy2(sys.argv[0], destination)
        # Copy plot files to folder
        for path in pic_paths:
            if os.path.isfile(path):
                shutil.copy2(path, destination)
                os.remove(path)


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
    plot_name : str
        Name for the exported plot.
    data_storage : str
        Method how the data should be stored. Available options:
            centralized : The raw data will copied only once. All other plots
                will reference this data via sym link.
            individual [default]: The complete raw data will be copied to a
                folder for every plot, respectively.

    Returns
    -------
    None.

    """
    publish_container = PublishOptions(src_datapath, dst_path, figure,
                                       plot_name, data_storage)
    publish_container.validate_input()
    publish_container.export()

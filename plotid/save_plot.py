#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Export a plot figure to a picture file.

Functions:
    save_plot(figure, str) -> path-like
"""

import warnings
import matplotlib
import matplotlib.pyplot as plt


def save_plot(figures, plot_names, figure_ids=[], extension="png"):
    """
    Export plot(s).

    Parameters
    ----------
    figure : list of/single figure object
        Figure that was tagged and now should be saved as picture.
    plot_name : str or list of str
        Names of the files where the plots will be saved to.
    figure_ids: str or list of str, optional
        IDs of the figures that will be added to the metadata of the exported images.
    extension : str, optional
        File extension for the plot export. Default is png.

    Returns
    -------
    plot_path : list of str
        Names of the created pictures.
    """
    # Check if figs is a valid figure or a list of valid figures
    if isinstance(figures, matplotlib.figure.Figure):
        figures = [figures]
    # PIL has different classes for different file formats. Therefore, the
    # type is checked to contain 'PIL' and 'ImageFile'.
    if all(x in str(type(figures)) for x in ["PIL", "ImageFile"]):
        figures = [figures]
    if not isinstance(figures, list):
        raise TypeError("Figures are not given as list.")
    if isinstance(plot_names, str):
        plot_names = [plot_names]

    if len(plot_names) < len(figures):
        warnings.warn(
            "There are more figures than plot names. The first name"
            " will be taken for all plots with an appended number."
        )
        first_name = plot_names[0]
        plot_names = [None] * len(figures)
        for i, _ in enumerate(plot_names):
            plot_names[i] = first_name + f"{i+1}"
    elif len(plot_names) > len(figures):
        raise IndexError("There are more plot names than figures.")

    plot_path = []
    exif_data_mpl = {
        "Title": "Heyho",
        "Author": "blub",
        "Description": "Identiplier",
        "Copyright": "R",
        "Comment": "Test",
    }

    for i, fig in enumerate(figures):
        if isinstance(fig, matplotlib.figure.Figure):
            plt.figure(fig)
            plot_path.append(plot_names[i] + ".tmp." + extension)
            plt.savefig(plot_path[i], metadata=exif_data_mpl)
        elif all(x in str(type(fig)) for x in ["PIL", "ImageFile"]):
            plot_path.append(plot_names[i] + ".tmp." + extension)
            img_exif = fig.getexif()
            # 270 or 0x010e is the EXIF identifier for "ImageDescription"
            img_exif[270] = figure_ids[i]
            fig.save(plot_path[i], exif=img_exif)
        else:
            raise TypeError(f"Figure number {i} is not a valid figure object.")

    return plot_path

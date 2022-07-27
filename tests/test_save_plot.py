# -*- coding: utf-8 -*-

"""
Unittests for save_plot
"""

import os
import unittest
import matplotlib.pyplot as plt
from plotid.save_plot import save_plot

FIGURE = plt.figure()
PLOT_NAME = 'PLOT_NAME'


class TestSavePlot(unittest.TestCase):
    """
    Class for all unittests of the save_plot module.
    """

    def test_save_plot(self):
        """  Test if save_plot succeeds with valid arguments. """
        plot_paths = save_plot(FIGURE, [PLOT_NAME], extension='jpg')
        self.assertIsInstance(plot_paths, list)
        os.remove(PLOT_NAME + '.jpg')

    def test_more_figs_than_names(self):
        """
        Test if a warning is raised if more figures than plot names are given.
        Additionally, check if files are named correctly.
        """
        with self.assertWarns(Warning):
            save_plot([FIGURE, FIGURE, FIGURE], [PLOT_NAME])
        for i in (1, 2, 3):
            assert os.path.isfile(PLOT_NAME + f'{i}.png')
            os.remove(PLOT_NAME + f'{i}.png')

    def test_more_names_than_figs(self):
        """ Test if  Error is raised if more names than figures are given. """
        with self.assertRaises(IndexError):
            save_plot([FIGURE, FIGURE], [PLOT_NAME, PLOT_NAME, PLOT_NAME])

    def test_wrong_fig_type(self):
        """ Test if Error is raised when not a figure object is given. """
        with self.assertRaises(TypeError):
            save_plot('figure', 'PLOT_NAME', extension='jpg')


if __name__ == '__main__':
    unittest.main()

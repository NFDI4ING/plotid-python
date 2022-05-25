# -*- coding: utf-8 -*-

'''
Unittests for save_plot
'''

import os
import unittest
import matplotlib.pyplot as plt
from save_plot import save_plot

figure = plt.figure()
plot_name = 'PLOT_NAME'


class TestSave_Plot(unittest.TestCase):

    def test_save_plot(self):
        save_plot(figure, plot_name, extension='jpg')
        os.remove(plot_name + '.jpg')

    def test_wrong_fig_type(self):
        with self.assertRaises(TypeError):
            save_plot('figure', 'PLOT_NAME', extension='jpg')


if __name__ == '__main__':
    unittest.main()

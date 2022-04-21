#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for TagPlot
'''
import unittest
from TagPlot import TagPlot
import numpy as np
import matplotlib.pyplot as plt


# %% Create data
x = np.linspace(0, 10, 100)
y = np.random.rand(100) + 2
y_2 = np.sin(x) + 2

# %% Create figure
color1 = 'black'
color2 = 'yellow'

# 1.Figure
fig1 = plt.figure()
plt.plot(x, y, color=color1)
plt.plot(x, y_2, color=color2)
plt.clf  # Close figure

# 2.Figure
fig2 = plt.figure()
plt.plot(x, y, color=color2)
plt.plot(x, y_2, color=color1)
plt.clf  # Close figure

fig = [fig1, fig2]

# Constants for tests
ProjectID = "MR01"
plot_engine = "matplotlib"
method = 1


class TestTagPlot(unittest.TestCase):

    def test_figures(self):
        with self.assertRaises(TypeError):
            TagPlot('fig', ProjectID, plot_engine, method)
        with self.assertRaises(TypeError):
            TagPlot(figs=fig1, prefix=ProjectID, engine=plot_engine)

    def test_prefix(self):
        with self.assertRaises(TypeError):
            TagPlot(fig, 3, plot_engine, method)

    def test_plotengine(self):
        with self.assertRaises(ValueError):
            TagPlot(fig, ProjectID, 1, method)
        with self.assertRaises(ValueError):
            TagPlot(fig, ProjectID, 'xyz', method)

    def test_idmethod(self):
        with self.assertRaises(TypeError):
            TagPlot(fig, ProjectID, plot_engine, method='(0,1)')
        with self.assertRaises(TypeError):
            TagPlot(fig, ProjectID, plot_engine, method='h')
        with self.assertRaises(TypeError):
            TagPlot(fig, ProjectID, plot_engine, method='[0,1]')

    def test_location(self):
        with self.assertRaises(TypeError):
            TagPlot(fig, ProjectID, plot_engine, method, location=1)
        with self.assertWarns(Warning):
            TagPlot(fig, ProjectID, plot_engine, method, location='up')


if __name__ == '__main__':
    unittest.main()

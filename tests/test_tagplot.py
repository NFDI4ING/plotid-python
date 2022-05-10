#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for tagplot
'''
import unittest
import numpy as np
import matplotlib.pyplot as plt
from tagplot import tagplot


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

# 2.Figure
fig2 = plt.figure()
plt.plot(x, y, color=color2)
plt.plot(x, y_2, color=color1)

fig = [fig1, fig2]

# Constants for tests
ProjectID = "MR01"
plot_engine = "matplotlib"
method = 1


class Test_tagplot(unittest.TestCase):

    def test_figures(self):
        with self.assertRaises(TypeError):
            tagplot('fig', ProjectID, plot_engine, method)
        with self.assertRaises(TypeError):
            tagplot(fig1, plot_engine, prefix=ProjectID)

    def test_prefix(self):
        with self.assertRaises(TypeError):
            tagplot(fig, plot_engine, 3, method)

    def test_plotengine(self):
        with self.assertRaises(ValueError):
            tagplot(fig, 1, ProjectID, method)
        with self.assertRaises(ValueError):
            tagplot(fig, 'xyz', ProjectID, method)

    def test_idmethod(self):
        with self.assertRaises(TypeError):
            tagplot(fig, plot_engine, ProjectID, method='(0,1)')
        with self.assertRaises(TypeError):
            tagplot(fig, plot_engine, ProjectID, method='h')
        with self.assertRaises(TypeError):
            tagplot(fig, plot_engine, ProjectID, method='[0,1]')

    def test_location(self):
        with self.assertRaises(TypeError):
            tagplot(fig, plot_engine, ProjectID, method, location=1)
        with self.assertWarns(Warning):
            tagplot(fig, plot_engine, ProjectID, method, location='up')


if __name__ == '__main__':
    unittest.main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for TagPlot_matplotlib
'''
import unittest
from src.plotid.TagPlot_matplotlib import TagPlot_matplotlib
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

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
method = 1
rotation = 90
position = (0.975, 0.35)


class TestTagPlot_matplotlib(unittest.TestCase):

    def test_mplfigures(self):
        [figs, ID] = TagPlot_matplotlib(
                        fig, ProjectID, method, rotation, position)
        self.assertIsInstance(figs[0], Figure)
        self.assertIsInstance(figs[1], Figure)
        with self.assertRaises(TypeError):
            TagPlot_matplotlib(3, ProjectID, method, rotation, position)


if __name__ == '__main__':
    unittest.main()

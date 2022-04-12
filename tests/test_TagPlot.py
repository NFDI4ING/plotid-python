#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for TagPlot
'''
import unittest
from TagPlot import TagPlot
from fcn_help.FST_colors import Colors
import sys
import numpy as np
from numpy import random
import matplotlib.pyplot as plt
plt.style.use('../fcn_help/FST.mplstyle')

sys.path.append("fcn_core")
sys.path.append("fcn_help")


ProjectID = "MR01"

# %% Plot engine
plot_engine = "matplotlib"

# %% Daten erzeugen
x = np.linspace(0, 10, 100)
y = random.rand(100) + 2
y_2 = np.sin(x) + 2


# %% figure erstellen

colors = Colors()  # create instance from class
color_list = colors.get_color_names()

# Plot erstellen
color1 = colors.get_rgb('black')
color2 = colors.get_rgb('yellow')

# 1.Figure
fig1 = plt.figure()
plt.plot(x, y, color=color1)
plt.plot(x, y_2, color=color2)

# 2.Figure
plt.clf  # Close figure
fig2 = plt.figure()
plt.plot(x, y, color=color2)
plt.plot(x, y_2, color=color1)

plt.clf  # Close figure

fig = [fig1, fig2]

# %% TagPlot
[figs, ID] = TagPlot(fig, ProjectID, plot_engine, method=1)


class TestTagPlot(unittest.TestCase):

    def test_idmethod(self):
        with self.assertRaises(TypeError):
            TagPlot(fig, ProjectID, plot_engine, method='(0,1)')
            TagPlot(fig, ProjectID, plot_engine, method='h')
            TagPlot(fig, ProjectID, plot_engine, method='[0,1]')


if __name__ == '__main__':
    unittest.main()

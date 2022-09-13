# -*- coding: utf-8 -*-
"""
Example workflow for integrating plotID.

With tagplot() an ID can be generated and printed on the plot. To export the
plot along with the corresponding research data and the plot generating
script use the function publish().
"""

# %% Import modules
import numpy as np
import matplotlib.pyplot as plt
from plotid.tagplot import tagplot
from plotid.publish import publish

# %% Set Project ID
PROJECT_ID = "MR05_"

# %% Create sample data
x = np.linspace(0, 10, 100)
y = np.random.rand(100) + 2
y_2 = np.sin(x) + 2

# %% Create sample figures

# 1. figure
IMG1 = 'image1.png'
FIG1 = plt.figure()
plt.plot(x, y, color='black')
plt.plot(x, y_2, color='yellow')
plt.savefig(IMG1)

# 2. figure
IMG2 = 'image2.png'
FIG2 = plt.figure()
plt.plot(x, y, color='blue')
plt.plot(x, y_2, color='red')
plt.savefig(IMG2)

# %% TagPlot

# If multiple figures should be tagged, figures must be provided as list.
FIGS_AS_LIST = [FIG1, FIG2]
IMGS_AS_LIST = [IMG1, IMG2]

# Example for how to use tagplot with matplotlib figures
# [TAGGED_FIGS, ID] = tagplot(FIGS_AS_LIST, 'matplotlib', location='west',
#                             id_method='random', prefix=PROJECT_ID)

# Example for how to use tagplot with image files
FIGS_AND_IDS = tagplot(IMGS_AS_LIST, 'image', prefix=PROJECT_ID,
                       id_method='time', location='west')

print(FIGS_AND_IDS.figure_ids)

# %% Publish
# Arguments: Source directory or files as list, destination directory, figures,
# plots or images.

publish(FIGS_AND_IDS, ['../README.md', '../docs', '../LICENSE'],
        '/home/chief/Dokumente/fst/plotid_python/data/', 'Bild')

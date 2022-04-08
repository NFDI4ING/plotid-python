# -*- coding: utf-8 -*-

import CreateID
from fcn_help.FST_colors import Colors
import matplotlib.pyplot as plt
plt.style.use('fcn_help/FST.mplstyle')
# %matplotlib qt
# %matplotlib inline

def TagPlot_matplotlib(figs, prefix, method):
    """
    Adds IDs to figures with matplotlib

    The ID is placed visual on the figure window and
    as Tag (Property of figure).
    TagPlot can tag multiple figures at once
    """
    # isinstance(figs, t)

    # Loop to create and position the IDs
    for i in range(len(figs)):

        # CreateID aufrufen
        ID = CreateID.CreateID(method)
        # ID = prefix + '_' +'Test'+str(i)
        ID = prefix + '_' + str(ID)
        # print(ID)
        fig = figs[i]
        # print(type(fig))
        plt.figure(fig.number)
        x_lim = plt.xlim()
        y_lim = plt.ylim()
        y_mitte = 0.4*(y_lim[1]+y_lim[0])
        plt.text(x=x_lim[1], y=y_mitte, s=ID, ha='left', rotation='vertical',
                 fontsize="small", wrap=True, color="grey")
        fig.tight_layout()
        # plt.draw()

    return(figs, ID)

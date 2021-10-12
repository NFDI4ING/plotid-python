# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 10:50:20 2021

@author: Richter
"""
import matplotlib
import matplotlib.pyplot as plt
plt.style.use('fcn_help/FST.mplstyle')
#%matplotlib qt  
#%matplotlib inline 
import numpy as np
from FST_colors import Colors
import CreateID

def TagPlot(figs,prefix, *method):
    
    """
    TagPlot adds IDs to figures
    The ID is placed visual on the figure window and as Tag (Property of figure)
    TagPlot can tag multiple figures at once
    """
    
    #%% Eingaben prüfen
    if prefix:
        pass
    else:
        raise RuntimeWarning("no prefix set")
        
    if figs:
        pass
    else:
        raise RuntimeWarning("no figures set")
        
    if method:
        method = method
    else:
        method = 1
        pass
    
    
    #isinstance(figs, t)
    
    #%% Schleife zur Erzeugung und Positionierung der IDs
    
    for i in range(len(figs)):
        #print(i)
        #CreateID aufrufen
        ID = CreateID.CreateID(method)
        #ID = prefix + '_' +'Test'+str(i)
        ID = prefix + '_' + str(ID)
        #print(ID)
        fig =figs[i]
        #print(type(fig))
        plt.figure(fig.number)
        x_lim = plt.xlim()
        y_lim = plt.ylim()
        y_mitte = 0.4*(y_lim[1]+y_lim[0])
        plt.text(x = x_lim[1], y = y_mitte, s = ID, ha='left', 
                 rotation='vertical', fontsize = "small", wrap=True, color = "grey")
        fig.tight_layout()
        #plt.draw()

    #%% Rückgabewerte
    return(figs, ID)
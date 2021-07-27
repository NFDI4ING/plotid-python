# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 10:50:20 2021

@author: Richter
"""
import matplotlib.pyplot as plt
plt.style.use('fcn_help/FST.mplstyle')
#%matplotlib qt  
#%matplotlib inline 
import numpy as np
from FST_colors import Colors

def TagPlot(figs,prefix):
    
    """
    TagPlot adds IDs to figures
    The ID is placed visual on the figure window and as Tag (Property of figure)
    TagPlot can tag multiple figures at once
    """
    
    ID = prefix + '_' +'Test'
    
    # figs.add_subplot(231)
    #%%
    b = figs.gca()
    a = figs.get_axes()
    print(a,b)
    figs.set_label('Hallo')
    x = np.linspace(0,10,100)
    y_2 = np.cos(x) +2 
    colors = Colors()
    plt.plot(x,y_2, color= colors.get_rgb('blue'))
    plt.draw()
    
    # Titel über get Funktion anpassen
    # figs ist ein Objekt einer bestimmten Klasse
    
    #Tag als Textobjekt im Diagramm
    
    
    
    
    
    return(figs, ID)
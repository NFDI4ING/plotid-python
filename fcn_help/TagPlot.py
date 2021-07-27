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

def TagPlot(figs,prefix):
    
    """
    TagPlot adds IDs to figures
    The ID is placed visual on the figure window and as Tag (Property of figure)
    TagPlot can tag multiple figures at once
    """
    
    #%% Eingaben prüfen
    
    #%% Schleife zur Erzeugung und Positionierung der IDs
    
    for i in range(len(figs)):
        print(i)
        ID = prefix + '_' +'Test'+str(i)
        print(ID)
        fig =figs[i]
        #plt.figure(i+1)
        plt.figure(fig.number)
        print(fig)
        test = fig.get_axes()
        print(test)
        x_lim = plt.xlim()
        y_lim = plt.ylim()
        y_mitte = 0.4*(y_lim[1]+y_lim[0])
        plt.text(x_lim[1], y_mitte, ID, ha='left', rotation=90, wrap=True)
        plt.draw()
        
    
    # #%% Figure um Graphen erweitern
    # x = np.linspace(0,10,100)
    # y_2 = np.cos(x) +2 
    # colors = Colors()
    # plt.plot(x,y_2, color= colors.get_rgb('blue'))
    
    # #%% Figure um Beschriftung x-Achse erweitern
    # plt.xlabel('x-Achse')
    
    #%% Textfeld mit ID anlegen
    # Position bestimmen
    #aktuelle Achse erhalten
    # Limits for relative Positioning
    # plt.text(10, 10, ID)
    #x_lim = figs.axes.get_xlim()

    #print(x_lim)
    #y_lim = 
    #plt.text(x_lim[1], y_mitte, ID, ha='left', rotation=90, wrap=True)
    #plt.draw()
    
    # Titel über get Funktion anpassen
    # figs ist ein Objekt einer bestimmten Klasse
    
    #Tag als Textobjekt im Diagramm
    
    
    
    #%% Rückgabewerte
    return(figs, ID)
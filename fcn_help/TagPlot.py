# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 10:50:20 2021

@author: Richter
"""
import matplotlib.pyplot as plt

def TagPlot(figs,prefix):
    
    """
    TagPlot adds IDs to figures
    The ID is placed visual on the figure window and as Tag (Property of figure)
    TagPlot can tag multiple figures at once
    """
    
    ID = prefix + '_' +'Test'
    
    rect = l, b, w, h
    figs.add_axes(rect)
    
    #n_axes = plt.getp(Axes)
    #print(n_axes)
   # ylim = plt.get(axes, 'YLim')

    
    #print("Funktion TagPlot aufgerufen")    
    #print(type(figs))
    
    # Titel über get Funktion anpassen
    # figs ist ein Objekt einer bestimmten Klasse
    
    #Tag als Textobjekt im Diagramm
    
    
    
    
    
    return(figs, ID)
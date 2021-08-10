# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 17:02:27 2021
CreateID
@author: Richter
"""
#%% Module importieren
import time


#%% Funktion


def CreateID():
    """
    %CreateID Creates an Identifier (str)
    %   Creates an (sometimes unique) identifier based on the selected method
    %   if no method is selected method 1 will be the default method

    Returns
    -------
    None.

    """
    ID = time.time()  # UNIX Time
    ID = hex(int(ID)) # Hexadezimalzahl
    time.sleep(0.5)   # Pause

    return ID


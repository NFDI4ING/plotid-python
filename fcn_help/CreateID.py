# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 17:02:27 2021
CreateID
@author: Richter
"""
#%% Module importieren
import time
import uuid

#%% Funktion


def CreateID(method = 1):
    """
    %CreateID Creates an Identifier (str)
    %   Creates an (sometimes unique) identifier based on the selected method
    %   if no method is selected method 1 will be the default method

    Returns 
    -------
    ID

    """
    if method == 1:
        ID = time.time()  # UNIX Time
        ID = hex(int(ID)) # Hexadezimalzahl
        time.sleep(0.5)   # Pause
    elif method == 2:
        ID = str(uuid.uuid4()) # creates a random UUID
        ID = ID[0:8]            # Verwendung der ersten 8 Ziffern
        time.sleep(0.5)   # Pause  
            

    return ID


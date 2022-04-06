# -*- coding: utf-8 -*-
"""
Created on Tue Jul 27 17:02:27 2021
CreateID
@author: Richter
"""
# %% Module importieren
import time
import uuid

# %% Funktion


def CreateID(method):
    """
    %   CreateID Creates an Identifier (str)
    %   Creates an (sometimes unique) identifier based on the selected method
    %   if no method is selected method 1 will be the default method

    Returns
    -------
    ID

    """
    if method == 1:
        ID = time.time()  # UNIX Time
        ID = hex(int(ID))  # convert time to hexadecimal
        time.sleep(0.5)   # break for avoiding duplicate IDs
    elif method == 2:
        ID = str(uuid.uuid4())  # creates a random UUID
        ID = ID[0:8]            # only use first 8 numbers
    return ID

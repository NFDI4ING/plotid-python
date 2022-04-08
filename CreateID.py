# -*- coding: utf-8 -*-

import time
import uuid

def CreateID(method):
    """
    Creates an Identifier (str)

    Creates an (sometimes unique) identifier based on the selected method
    if no method is selected method 1 will be the default method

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
    else:
        raise RuntimeWarning(
            'Your chosen ID method "{}" is not supported.\n'.format(method)
            + 'At the moment these methods are available:\n'
            + '"1": Unix time converted to hexadecimal\n'
            + '"2": Random UUID')
    return ID

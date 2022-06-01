# -*- coding: utf-8 -*-
"""
Create an identifier to print it on a plot.

Functions:
    create_id(int) -> string
"""
import time
import uuid


def create_id(id_method):
    """
    Create an Identifier (str).

    Creates an (sometimes unique) identifier based on the selected method
    if no method is selected method 1 will be the default method

    Returns
    -------
    ID
    """
    if id_method == 1:
        ID = time.time()  # UNIX Time
        ID = hex(int(ID))  # convert time to hexadecimal
        time.sleep(0.5)   # break for avoiding duplicate IDs
    elif id_method == 2:
        ID = str(uuid.uuid4())  # creates a random UUID
        ID = ID[0:8]            # only use first 8 numbers
    else:
        raise ValueError(
            f'Your chosen ID method "{id_method}" is not supported.\n'
            'At the moment these methods are available:\n'
            '"1": Unix time converted to hexadecimal\n'
            '"2": Random UUID')
    return ID

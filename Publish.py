#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import shutil
import sys


def Publish(src_datapath, dst_dirname):
    """
    Save plot, data and measuring script.

    Parameters
    ----------
    src_datapath : string
        Path to data that should be published.
    dst_dirname : string
        Name for the destination directory.

    Returns
    -------
    None.

    """
    #parent_dir = os.getcwd()
    #print(parent_dir)
    # os.mkdir('data')
    
    # Copy data to folder
    shutil.copytree(src_datapath, dst_dirname, dirs_exist_ok=True)
    # Copy script that calls this function to folder
    shutil.copy2(sys.argv[0], dst_dirname)
    return

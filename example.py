# -*- coding: utf-8 -*-
"""
Created on Tue Jul 20 12:22:33 2021
example workflow for integrating plotIDs
@author: Richter
"""

# Module einbinden
import sys
import numpy as np
from numpy import random

# Pfade hinzufügen

sys.path.append("fcn_core")
sys.path.append("fcn_help")
                

# Project ID

ProjectID= "MR01"

#Data
x = np.linspace(0,10,100)
y= random.rand(100) + 2
dataset1 = [x,y]
file = open("test_data.py", "w")
file.write(dataset1)





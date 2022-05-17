# -*- coding: utf-8 -*-
"""
Created on Tue Oct 12 13:09:35 2021.

@author: Richter
"""

# Test des Moduls filecmp — File and Directory Comparisons

import filecmp

a = filecmp.cmp("2.py", "test_git.py")
print(a)

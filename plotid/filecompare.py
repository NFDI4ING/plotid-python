# -*- coding: utf-8 -*-
"""Compare if data already exists in published folder to avoid redundancy."""

# Test des Moduls filecmp — File and Directory Comparisons

import filecmp

a = filecmp.cmp("2.py", "test_git.py")
print(a)

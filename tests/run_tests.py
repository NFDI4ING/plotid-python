# -*- coding: utf-8 -*-

import unittest

loader = unittest.TestLoader()
tests = loader.discover('.')
testRunner = unittest.runner.TextTestRunner(verbosity=2)
testRunner.run(tests)

# -*- coding: utf-8 -*-
"""
Runner for all tests regarding the plotid project.

Includes starting all tests and measuring the code coverage.
"""

import unittest
import coverage

cov = coverage.Coverage()
cov.start()

loader = unittest.TestLoader()
tests = loader.discover('tests')
testRunner = unittest.runner.TextTestRunner(verbosity=2)

result = testRunner.run(tests)
cov.stop()
cov.save()
cov.report(show_missing=True)

if result.wasSuccessful():
    exit(0)
else:
    exit(1)

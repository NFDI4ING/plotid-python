# -*- coding: utf-8 -*-

import unittest
import coverage

cov = coverage.Coverage()
cov.start()

loader = unittest.TestLoader()
tests = loader.discover('tests')
testRunner = unittest.runner.TextTestRunner(verbosity=2)


testRunner.run(tests)
cov.stop()
cov.save()
cov.report()

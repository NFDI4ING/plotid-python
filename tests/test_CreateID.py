#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for CreateID
'''
import unittest
import CreateID


class TestCreateID(unittest.TestCase):

    def test_existence(self):
        self.assertIsInstance(CreateID.CreateID(1), str)
        self.assertIsInstance(CreateID.CreateID(2), str)

    def test_errors(self):
        with self.assertRaises(ValueError):
            CreateID.CreateID(3)
        with self.assertRaises(ValueError):
            CreateID.CreateID('h')

    def test_length(self):
        self.assertEqual(len(CreateID.CreateID(1)), 10)
        self.assertEqual(len(CreateID.CreateID(2)), 8)


if __name__ == '__main__':
    unittest.main()

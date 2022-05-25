#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Unittests for CreateID
'''
import unittest
from create_id import create_id


class TestCreateID(unittest.TestCase):

    def test_existence(self):
        self.assertIsInstance(create_id(1), str)
        self.assertIsInstance(create_id(2), str)

    def test_errors(self):
        with self.assertRaises(ValueError):
            create_id(3)
        with self.assertRaises(ValueError):
            create_id('h')

    def test_length(self):
        self.assertEqual(len(create_id(1)), 10)
        self.assertEqual(len(create_id(2)), 8)


if __name__ == '__main__':
    unittest.main()

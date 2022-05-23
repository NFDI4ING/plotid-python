# -*- coding: utf-8 -*-

'''
Unittests for Publish
'''

import unittest
import os
import sys
import shutil
import base64
import matplotlib.pyplot as plt
from unittest.mock import patch
from publish import publish

SRC_DIR = 'test_src_folder'
IMG_DATA = b'iVBORw0KGgoAAAANSUhEUgAAAUAAAAFAAgMAAACw/k05AAAACXBIWXMAAA7DAAAOwwHHb6hkAAAAGXRFWHRTb2Z0d2FyZQB3d3cuaW5rc2NhcGUub3Jnm+48GgAAAAxQTFRFAAAAHBwcVFRU////6irJIAAAAIVJREFUeNrt3TERACAQBLHTgQlMU6GQDkz8MF9kBcTCJmrY2IWtJPMWdoBAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAv+A5RMHtesBZRvjTSF8ofkAAAAASUVORK5CYII='  # noqa: E501
PIC_NAME = 'test_picture'
DST_DIR = 'test_dst_folder'
DST_PARENT_DIR = 'test_parent'
DST_PATH = os.path.join(DST_PARENT_DIR, DST_DIR)
INVISIBLE_PATH = os.path.join(DST_PARENT_DIR, '.' + DST_DIR)
fig = plt.figure()


class TestPublish(unittest.TestCase):

    def setUp(self):
        os.makedirs(SRC_DIR, exist_ok=True)
        os.makedirs(DST_PARENT_DIR, exist_ok=True)
        with open(PIC_NAME, "wb") as test_pic:
            test_pic.write(base64.decodebytes(IMG_DATA))

    # Skip test if tests are run from command line.
    @unittest.skipIf(not os.path.isfile(sys.argv[0]), 'Publish is not called '
                     'from a Python script. Therefore, the script cannot be '
                     'copied.')
    def test_publish(self):
        publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'individual')
        assert os.path.isfile(os.path.join(DST_PATH, PIC_NAME + '.png'))

    def test_src_directory(self):
        with self.assertRaises(FileNotFoundError):
            publish('not_existing_folder', DST_PATH, fig,
                    PIC_NAME, 'individual')

    def test_dst_directory(self):
        with self.assertRaises(FileNotFoundError):
            publish(SRC_DIR, 'not_existing_folder',
                    fig, PIC_NAME, 'individual')

    # Skip test if tests are run from command line.
    @unittest.skipIf(not os.path.isfile(sys.argv[0]), 'Publish is not called '
                     'from a Python script. Therefore, the script cannot be '
                     'copied.')
    def test_dst_already_exists_yes(self):
        os.mkdir(DST_PATH)
        # Mock user input as 'yes'
        with patch('builtins.input', return_value='yes'):
            publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'individual')

    # Skip test if tests are run from command line.
    @unittest.skipIf(not os.path.isfile(sys.argv[0]), 'Publish is not called '
                     'from a Python script. Therefore, the script cannot be '
                     'copied.')
    def test_dst_already_exists_no(self):
        os.mkdir(DST_PATH)
        # Mock user input as 'no'
        with patch('builtins.input', return_value='no'):
            with self.assertRaises(RuntimeError):
                publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'individual')

    # Skip test if tests are run from command line.
    @unittest.skipIf(not os.path.isfile(sys.argv[0]), 'Publish is not called '
                     'from a Python script. Therefore, the script cannot be '
                     'copied.')
    def test_dst_already_exists_empty(self):
        os.mkdir(DST_PATH)
        # Mock user input as empty (no should be default).
        with patch('builtins.input', return_value=''):
            with self.assertRaises(RuntimeError):
                publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'individual')

    # Skip test if tests are run from command line.
    @unittest.skipIf(not os.path.isfile(sys.argv[0]), 'Publish is not called '
                     'from a Python script. Therefore, the script cannot be '
                     'copied.')
    def test_dst__invisible_already_exists(self):
        os.mkdir(INVISIBLE_PATH)
        publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'individual')

    def test_picture(self):
        with self.assertRaises(TypeError):
            publish(SRC_DIR, DST_PATH, 'fig', PIC_NAME, 'individual')

    def test_data_storage(self):
        with self.assertRaises(ValueError):
            publish(SRC_DIR, DST_PATH, fig, PIC_NAME, 'none_existing_method')

    def tearDown(self):
        shutil.rmtree(SRC_DIR)
        shutil.rmtree(DST_PARENT_DIR)
        os.remove(PIC_NAME)


if __name__ == '__main__':
    unittest.main()

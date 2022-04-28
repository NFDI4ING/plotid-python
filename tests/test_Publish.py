# -*- coding: utf-8 -*-

'''
Unittests for Publish
'''

import unittest
import os
import shutil
import base64
from Publish import Publish

SRC_DIR = 'test_src_folder'
IMG_DATA = b'iVBORw0KGgoAAAANSUhEUgAAAUAAAAFAAgMAAACw/k05AAAACXBIWXMAAA7DAAAOwwHHb6hkAAAAGXRFWHRTb2Z0d2FyZQB3d3cuaW5rc2NhcGUub3Jnm+48GgAAAAxQTFRFAAAAHBwcVFRU////6irJIAAAAIVJREFUeNrt3TERACAQBLHTgQlMU6GQDkz8MF9kBcTCJmrY2IWtJPMWdoBAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAoFAIBAIBAKBQCAQCAQCgUAgEAgEAv+A5RMHtesBZRvjTSF8ofkAAAAASUVORK5CYII='
PIC_NAME = 'test_picture.png'
DST_DIR = 'test_dst_folder'
DST_PARENT_DIR = 'test_parent'
DST_PATH = os.path.join(DST_PARENT_DIR, DST_DIR)


class TestPublish(unittest.TestCase):

    def setUp(self):
        os.makedirs(SRC_DIR, exist_ok=True)
        os.makedirs(DST_PARENT_DIR, exist_ok=True)
        with open(PIC_NAME, "wb") as f:
            f.write(base64.decodebytes(IMG_DATA))

    # This test fails if called from command line, because
    # Publish then fails to copy the calling script to the destination folder.
    # def test_publish(self):
    #     Publish(SRC_DIR, DST_PATH, PIC_NAME, 'individual')
    #     assert os.path.isfile(os.path.join(DST_PATH, PIC_NAME))

    def test_src_directory(self):
        with self.assertRaises(FileNotFoundError):
            Publish('not_existing_folder', DST_PATH, PIC_NAME, 'individual')

    def test_dst_directory(self):
        with self.assertRaises(FileNotFoundError):
            Publish(SRC_DIR, 'not_existing_folder', PIC_NAME, 'individual')

    # Need mocks for this test to simulate user input
    # def test_dst_already_exists(self):
    #     os.mkdir(DST_PATH)
    #     with self.assertWarns(Warning):
    #         Publish(SRC_DIR, DST_PATH, PIC_NAME, 'individual')

    def test_picture(self):
        with self.assertRaises(TypeError):
            Publish(SRC_DIR, DST_PATH, 'none_existing_pic', 'individual')

    def test_data_storage(self):
        with self.assertRaises(ValueError):
            Publish(SRC_DIR, DST_PATH, PIC_NAME, 'none_existing_method')

    def tearDown(self):
        shutil.rmtree(SRC_DIR)
        shutil.rmtree(DST_PARENT_DIR)
        os.remove(PIC_NAME)


if __name__ == '__main__':
    unittest.main()

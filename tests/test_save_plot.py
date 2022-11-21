# -*- coding: utf-8 -*-

"""
Unittests for save_plot
"""

import os
import unittest
import matplotlib.pyplot as plt
from PIL import Image
from plotid.save_plot import save_plot

FIGURE = plt.figure()
PLOT_NAME = "PLOT_NAME"
IMG1 = "image1.png"
IMG2 = "image2.jpg"
IDS = ["ID0", "ID1", "ID2"]


class TestSavePlot(unittest.TestCase):
    """
    Class for all unittests of the save_plot module.
    """

    def setUp(self):
        plt.savefig(IMG1)
        plt.savefig(IMG2)

    def test_save_plot_matplotlib(self):
        """
        Test if save_plot succeeds with valid arguments using the matplotlib engine.
        Check if ID was NOT set in metadata.
        """
        plot_paths = save_plot(FIGURE, [PLOT_NAME], extension="jpg")
        self.assertIsInstance(plot_paths, list)
        img_exif = Image.open(plot_paths[0]).getexif()
        assert 270 not in img_exif
        os.remove(PLOT_NAME + ".tmp.jpg")

    def test_save_plot_image_png(self):
        """
        Test if save_plot succeeds with valid arguments using the image engine
        and a png file. Check if IDs are in metadata.
        """
        img1 = Image.open(IMG1)
        plot_paths = save_plot(img1, [PLOT_NAME], figure_ids=[IDS[1]])
        self.assertIsInstance(plot_paths, list)
        img_exif = Image.open(plot_paths[0]).getexif()
        assert img_exif[270] == IDS[1]
        os.remove(PLOT_NAME + ".tmp.png")

    def test_save_plot_image_jpg(self):
        """
        Test if save_plot succeeds with valid arguments using the image engine
        and a list of jpg files. Check if IDs are in metadata.
        """
        img2 = Image.open(IMG2)
        imgs_as_list = [img2, img2]
        plot_paths = save_plot(
            imgs_as_list, [PLOT_NAME], extension="jpg", figure_ids=IDS[0:2]
        )
        self.assertIsInstance(plot_paths, list)
        for i in (1, 2):
            img_exif = Image.open(plot_paths[i - 1]).getexif()
            assert img_exif[270] == IDS[i - 1]
            os.remove(PLOT_NAME + f"{i}.tmp.jpg")

    def test_more_figs_than_names(self):
        """
        Test if a warning is raised if more figures than plot names are given.
        Additionally, check if files are named correctly and IDs are set in exif
        metadata.
        """
        with self.assertWarns(Warning):
            plot_paths = save_plot(
                [FIGURE, FIGURE, FIGURE], [PLOT_NAME], figure_ids=IDS
            )
        for i in (1, 2, 3):
            assert os.path.isfile(PLOT_NAME + f"{i}.tmp.png")
            img_exif = Image.open(plot_paths[i]).getexif()
            assert img_exif[270] == IDS[i - 1]
            os.remove(PLOT_NAME + f"{i}.tmp.png")

    def test_more_names_than_figs(self):
        """Test if  Error is raised if more names than figures are given."""
        with self.assertRaises(IndexError):
            save_plot([FIGURE, FIGURE], [PLOT_NAME, PLOT_NAME, PLOT_NAME])

    def test_wrong_fig_type(self):
        """Test if Error is raised when not a figure object is given."""
        with self.assertRaises(TypeError):
            save_plot("figure", "PLOT_NAME", extension="jpg")

    def test_wrong_fig_in_list(self):
        """
        Test if Error is raised when one figure is invalid in a list of
        valid figures.
        """
        with self.assertRaises(TypeError):
            save_plot([FIGURE, "figure", FIGURE], "PLOT_NAME", extension="jpg")
        os.remove("PLOT_NAME1.tmp.jpg")

    def tearDown(self):
        os.remove(IMG1)
        os.remove(IMG2)


if __name__ == "__main__":
    unittest.main()

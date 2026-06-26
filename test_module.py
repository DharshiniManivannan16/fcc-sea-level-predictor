import unittest
import sea_level_predictor
import matplotlib as mpl

class SeaLevelPredictorTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected plot title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual_x = self.ax.get_xlabel()
        actual_y = self.ax.get_ylabel()
        self.assertEqual(actual_x, "Year", "Expected x-label to be 'Year'")
        self.assertEqual(actual_y, "Sea Level (inches)", "Expected y-label to be 'Sea Level (inches)'")

    def test_data_lines(self):
        # Check if there are lines plotted
        lines = self.ax.get_lines()
        self.assertEqual(len(lines), 2, "Expected 2 lines of best fit to be plotted.")

if __name__ == "__main__":
    unittest.main()

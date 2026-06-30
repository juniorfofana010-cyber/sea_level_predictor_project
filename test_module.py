import unittest
import sea_level_predictor
import matplotlib.pyplot as plt

class SeaLevelPredictorTestCase(unittest.TestCase):
    def setUp(self):
        self.fig = sea_level_predictor.draw_plot()

    def test_plot(self):
        self.assertIsInstance(self.fig, plt.Figure)

if __name__ == "__main__":
    unittest.main()
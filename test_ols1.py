import unittest
import ols1 as m

class T(unittest.TestCase):
    def test_line(self):
        slope, intercept = m.ols([1.0, 2.0, 3.0], [3.0, 5.0, 7.0])
        self.assertAlmostEqual(slope, 2.0)
        self.assertAlmostEqual(intercept, 1.0)

    def test_flat_x(self):
        with self.assertRaises(ValueError):
            m.ols([1.0, 1.0], [2.0, 4.0])


    def test_r2(self):
        self.assertAlmostEqual(m.r_squared([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]), 1.0)

if __name__ == "__main__":
    unittest.main()

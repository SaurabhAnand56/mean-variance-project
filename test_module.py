import unittest
from mean_var_std import calculate

class TestMeanVarStd(unittest.TestCase):
    def test_calculate_valid_input(self):
        data = [0,1,2,3,4,5,6,7,8]
        result = calculate(data)

        self.assertIsInstance(result, dict)
        self.assertEqual(result['mean'][2], 4.0)
        self.assertEqual(result['max'][2], 8)
        self.assertEqual(result['min'][2], 0)
        self.assertEqual(result['sum'][2], 36)

        self.assertEqual(result['mean'][0], [3.0, 4.0, 5.0])
        self.assertEqual(result['mean'][1], [1.0, 4.0, 7.0])

    def test_calculate_invalid_length(self):
        with self.assertRaises(ValueError):
            calculate([1,2,3])

if __name__ == '__main__':
    unittest.main()

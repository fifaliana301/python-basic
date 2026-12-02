import unittest
from mon_package.mon_module import my_split

class TestMonModule(unittest.TestCase):
    def test_simple_input(self):
        input = 'salut ca va'
        output = my_split(input)
        expected = ['salut', 'ca', 'va']
        self.assertEqual(output, expected)

    def test_no_separator(self):
        input = 'salut ca va'
        output = my_split(input)
        self.assertNotEqual(output, ['salut', 'ca', 'va'])

    def test_is(self):
        a = [1, 2]
        b = [1, 2]
        c = a
        self.assertIs(a, c)
        self.assertIsNot(b, a)


if __name__ == "__main__":
    unittest.main()
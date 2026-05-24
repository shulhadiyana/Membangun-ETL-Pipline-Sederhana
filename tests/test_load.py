import unittest
import os
import sys
sys.path.append('..')
from utils.load import load_to_csv

class TestLoad(unittest.TestCase):
    def test_load_to_csv(self):
        data = [{'col1': 'a', 'col2': 1}]
        filename = 'test_output.csv'
        load_to_csv(data, filename)
        self.assertTrue(os.path.exists(filename))
        os.remove(filename)

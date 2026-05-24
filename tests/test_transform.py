import unittest
import sys
sys.path.append('..')
from utils.transform import clean_price, clean_rating, clean_colors, clean_size, clean_gender, transform_data

class TestTransform(unittest.TestCase):
    def test_clean_price(self):
        self.assertEqual(clean_price("$29.99"), 479840)
        self.assertIsNone(clean_price("invalid"))
    
    def test_clean_rating(self):
        self.assertEqual(clean_rating("4.8 / 5"), 4.8)
        self.assertIsNone(clean_rating("Invalid Rating"))
    
    def test_clean_colors(self):
        self.assertEqual(clean_colors("3 Colors"), 3)
        self.assertIsNone(clean_colors("No"))
    
    def test_clean_size(self):
        self.assertEqual(clean_size("Size: XL"), "XL")
        self.assertEqual(clean_size("M"), "M")
    
    def test_clean_gender(self):
        self.assertEqual(clean_gender("Gender: Women"), "Women")
        self.assertEqual(clean_gender("Men"), "Men")
    
    def test_transform_data(self):
        raw = [{
            'title': 'Product A',
            'price': '$10.00',
            'rating': '4.0 / 5',
            'colors': '2 Colors',
            'size': 'Size: S',
            'gender': 'Gender: Unisex',
            'timestamp': '2025-01-01'
        }]
        cleaned = transform_data(raw)
        self.assertEqual(len(cleaned), 1)
        self.assertEqual(cleaned[0]['price'], 160000)
        self.assertEqual(cleaned[0]['rating'], 4.0)

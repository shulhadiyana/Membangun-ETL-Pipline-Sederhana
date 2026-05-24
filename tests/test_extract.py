import unittest
from unittest.mock import patch, Mock
import sys
sys.path.append('..')
from utils.extract import scrape_page

class TestExtract(unittest.TestCase):
    @patch('utils.extract.requests.get')
    def test_scrape_page_success(self, mock_get):
        # Mock HTML yang sesuai dengan struktur website asli
        mock_response = Mock()
        mock_response.text = '''
        <div class="collection-card">
            <div class="product-details">
                <h3 class="product-title">Cool T-Shirt</h3>
                <div class="price-container"><span class="price">$29.99</span></div>
                <p>Rating: ⭐ 4.5 / 5</p>
                <p>5 Colors</p>
                <p>Size: L</p>
                <p>Gender: Men</p>
            </div>
        </div>
        '''
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        products = scrape_page("http://fake.com")
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0]['title'], "Cool T-Shirt")
        self.assertEqual(products[0]['price'], "$29.99")
        self.assertEqual(products[0]['rating'], "Rating: ⭐ 4.5 / 5")
        self.assertEqual(products[0]['colors'], "5 Colors")
        self.assertEqual(products[0]['size'], "Size: L")
        self.assertEqual(products[0]['gender'], "Gender: Men")

    @patch('utils.extract.requests.get')
    def test_scrape_page_error(self, mock_get):
        mock_get.side_effect = Exception("Network error")
        products = scrape_page("http://fake.com")
        self.assertEqual(products, [])

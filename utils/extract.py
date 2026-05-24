import requests
from bs4 import BeautifulSoup
from datetime import datetime
import logging
import time
import random

logging.basicConfig(level=logging.INFO)

def scrape_page(url: str) -> list:
    products = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        # Mencari semua card produk
        cards = soup.find_all('div', class_='collection-card')
        if not cards:
            logging.warning(f"Tidak ada collection-card di {url}")
            return []

        for card in cards:
            try:
                # Title
                title_elem = card.find('h3', class_='product-title')
                title = title_elem.text.strip() if title_elem else 'Unknown Product'
                
                # Price
                price_elem = card.find('span', class_='price')
                price_raw = price_elem.text.strip() if price_elem else '$0.00'
                
                # Detail lainnya (Rating, Colors, Size, Gender) ada di dalam <div class="product-details">
                details = card.find('div', class_='product-details')
                if not details:
                    continue
                
                p_tags = details.find_all('p')
                # Urutan: index 0 = Rating, 1 = Colors, 2 = Size, 3 = Gender
                if len(p_tags) >= 4:
                    rating_raw = p_tags[0].text.strip()
                    colors_raw = p_tags[1].text.strip()
                    size_raw = p_tags[2].text.strip()
                    gender_raw = p_tags[3].text.strip()
                else:
                    rating_raw = 'Invalid Rating'
                    colors_raw = '0 Colors'
                    size_raw = ''
                    gender_raw = ''
                
                products.append({
                    'title': title,
                    'price': price_raw,
                    'rating': rating_raw,
                    'colors': colors_raw,
                    'size': size_raw,
                    'gender': gender_raw,
                    'timestamp': datetime.now().isoformat()
                })
            except Exception as e:
                logging.warning(f"Gagal parsing card: {e}")
                continue
    except Exception as e:
        logging.error(f"Gagal mengambil {url}: {e}")
    return products

def scrape_all_pages(base_url: str, max_pages: int = 50, target_items: int = 1000) -> list:
    all_products = []
    for page in range(1, max_pages + 1):
        # Halaman 1 = base_url, halaman 2 = base_url/page2, dst.
        if page == 1:
            url = base_url
        else:
            url = f"{base_url}page{page}"
        logging.info(f"Scraping {url}")
        products = scrape_page(url)
        all_products.extend(products)
        if len(all_products) >= target_items:
            logging.info(f"Target {target_items} produk tercapai, berhenti.")
            break
        time.sleep(random.uniform(0.5, 1.5))  # Jeda agar tidak diblokir
    logging.info(f"Total produk yang diekstrak: {len(all_products)}")
    return all_products[:target_items]

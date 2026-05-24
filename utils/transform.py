import re
import logging
from typing import List, Dict

def clean_price(price_str: str) -> int:
    try:
        match = re.search(r'[\d,\.]+', price_str)
        if not match:
            raise ValueError("No numeric value found")
        price_clean = match.group().replace(',', '')
        price_float = float(price_clean)
        return int(price_float * 16000)
    except Exception as e:
        logging.warning(f"Price cleaning failed for '{price_str}': {e}")
        return None

def clean_rating(rating_str: str) -> float:
    try:
        match = re.search(r'(\d+(?:\.\d+)?)\s*/\s*\d+', rating_str)
        if match:
            return float(match.group(1))
        else:
            return None
    except Exception:
        return None

def clean_colors(colors_str: str) -> int:
    try:
        match = re.search(r'(\d+)', colors_str)
        return int(match.group(1)) if match else None
    except Exception:
        return None

def clean_size(size_str: str) -> str:
    size_str = size_str.strip()
    if size_str.lower().startswith('size:'):
        return size_str[5:].strip()
    return size_str if size_str else None

def clean_gender(gender_str: str) -> str:
    gender_str = gender_str.strip()
    if gender_str.lower().startswith('gender:'):
        return gender_str[7:].strip()
    return gender_str if gender_str else None

def is_invalid(product: Dict) -> bool:
    if product.get('title') == 'Unknown Product':
        return True
    if product.get('price') is None:
        return True
    if product.get('rating') is None:
        return True
    if product.get('colors') is None:
        return True
    if product.get('size') is None or product.get('size') == '':
        return True
    if product.get('gender') is None or product.get('gender') == '':
        return True
    return False

def transform_data(raw_products: List[Dict]) -> List[Dict]:
    cleaned = []
    seen = set()
    
    for prod in raw_products:
        prod_clean = {
            'title': prod.get('title', '').strip(),
            'price': clean_price(prod.get('price', '')),
            'rating': clean_rating(prod.get('rating', '')),
            'colors': clean_colors(prod.get('colors', '')),
            'size': clean_size(prod.get('size', '')),
            'gender': clean_gender(prod.get('gender', '')),
            'timestamp': prod.get('timestamp')
        }
        
        if is_invalid(prod_clean):
            continue
        
        key = (prod_clean['title'], prod_clean['price'], prod_clean['rating'],
               prod_clean['colors'], prod_clean['size'], prod_clean['gender'])
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(prod_clean)
    
    logging.info(f"Transformed data: {len(cleaned)} valid products (from {len(raw_products)})")
    return cleaned

from utils.extract import scrape_all_pages
from utils.transform import transform_data
from utils.load import load_to_csv
import logging

def main():
    logging.info("Starting ETL Pipeline")
    base_url = "https://fashion-studio.dicoding.dev/"
    raw_data = scrape_all_pages(base_url, max_pages=50, target_items=1000)
    clean_data = transform_data(raw_data)
    load_to_csv(clean_data, 'products.csv')
    print(f"Data saved to CSV only. Total {len(clean_data)} products.")
    logging.info("ETL Pipeline finished")

if __name__ == "__main__":
    main()

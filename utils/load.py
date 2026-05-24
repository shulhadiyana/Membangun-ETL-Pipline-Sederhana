import csv
import logging
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from typing import List, Dict

def load_to_csv(data: List[Dict], filename: str = 'products.csv') -> None:
    if not data:
        logging.warning("No data to save to CSV.")
        return
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        logging.info(f"Data saved to {filename}")
    except Exception as e:
        logging.error(f"Failed to save CSV: {e}")
        raise

def load_to_google_sheets(data: List[Dict], credentials_file: str = 'google-sheets-api.json', sheet_name: str = None) -> str:
    if not data:
        logging.warning("No data to save to Google Sheets.")
        return ""
    try:
        scope = ['https://spreadsheets.google.com/feeds',
                 'https://www.googleapis.com/auth/drive']
        creds = ServiceAccountCredentials.from_json_keyfile_name(credentials_file, scope)
        client = gspread.authorize(creds)
        
        if sheet_name is None:
            sheet_name = f"Fashion_Studio_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        spreadsheet = client.create(sheet_name)
        spreadsheet.share(None, perm_type='anyone', role='writer')
        
        sheet = spreadsheet.get_worksheet(0)
        headers = list(data[0].keys())
        rows = [list(row.values()) for row in data]
        sheet.update([headers] + rows, value_input_option='USER_ENTERED')
        
        url = f"https://docs.google.com/spreadsheets/d/{spreadsheet.id}"
        logging.info(f"Data uploaded to Google Sheets: {url}")
        return url
    except Exception as e:
        logging.error(f"Failed to upload to Google Sheets: {e}")
        raise

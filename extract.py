import requests
import json
import time
from datetime import datetime

class DataExtractor:
    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3/coins/markets"
        self.params = {
            'vs_currency': 'usd',
            'order': 'market_cap_desc',
            'per_page': 20,
            'page': 1,
            'sparkline': 'false'
        }
    
    def extract_data(self):
        try:
            print(f"Extracting data at {datetime.now()}")
            response = requests.get(self.base_url, params=self.params)
            
            if response.status_code == 200:
                data = response.json()
                # Raw JSON save kar lenge logging ke liye
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                with open(f"raw_data_{timestamp}.json", "w") as f:
                    json.dump(data, f, indent=2)
                print(f"Successfully extracted {len(data)} coins")
                return data
            else:
                print(f"API Error: {response.status_code}")
                return None
        except Exception as e:
            print(f"Extraction error: {e}")
            return None
    
    def extract_with_rate_limit(self):
        data = self.extract_data()
        if data is None:
            print("Rate limited, waiting 60 seconds...")
            time.sleep(60)
            return self.extract_data()
        return data
    


if __name__ == "__main__":
    e = DataExtractor()
    data = e.extract_data()
    print(data)





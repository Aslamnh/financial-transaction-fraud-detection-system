import os
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("COINGECKO_API_KEY")

# Endpoint data pasar Bitcoin / token lain
url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 20,
    "page": 1,
    "sparkline": False
}
headers = {
    "x-cg-demo-api-key": API_KEY  # Gunakan x-cg-pro-api-key jika memakai paket Pro
}

response = requests.get(url, headers=headers, params=params)

if response.status_code == 200:
    data = response.json()
    df = pd.DataFrame(data)[["id", "current_price", "total_volume", "high_24h", "low_24h", "price_change_percentage_24h"]]
    print("Fetch Berhasil!\n")
    print(df.head())
else:
    print(f"Error {response.status_code}: {response.text}")
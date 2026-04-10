import os
import requests
import pandas as pd

# Replace with your API key before running
API_KEY = "ce5189b025684409b1ce179e05f50da3"

url = "https://newsapi.org/v2/top-headlines"

params = {
    "country": "us",
    "apiKey": API_KEY
}

response = requests.get(url, params=params)
data = response.json()

if response.status_code == 200 and data.get("status") == "ok":
    df = pd.DataFrame(data.get("articles", []))
    
    # Clean basic fields
    df["source"] = df["source"].apply(lambda x: x["name"] if isinstance(x, dict) else None)
    
    df = df[["source", "author", "title", "description", "publishedAt", "url"]]
    
    df.to_csv("raw_data.csv", index=False)
    print("✅ Data collected and saved as raw_data.csv")
else:
    print("API Error:", data)
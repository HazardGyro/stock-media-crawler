import os
from dotenv import load_dotenv
import requests

load_dotenv()

api_key = os.getenv("UNSPLASH_ACCESS_KEY", "")
print(f"API Key: {api_key}")
print(f"API Key length: {len(api_key)}")

if api_key:
    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {api_key}"}
    params = {"query": "nature", "per_page": 5}
    
    print(f"\nMaking request to: {url}")
    response = requests.get(url, headers=headers, params=params)
    
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total results: {data.get('total', 0)}")
        print(f"Results count: {len(data.get('results', []))}")
        print("✅ Unsplash API is working!")
    else:
        print(f"❌ Error: {response.text}")
else:
    print("❌ No API key found!")

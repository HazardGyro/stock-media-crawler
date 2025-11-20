import requests
import json

url = "http://localhost:8000/search"
data = {
    "query": "nature",
    "media_type": "image",
    "limit": 30  # Same as frontend
}

print(f"Request: limit={data['limit']}")

response = requests.post(url, json=data)

if response.status_code == 200:
    results = response.json()
    
    # Count by source
    by_source = {}
    for item in results:
        source = item["source"]
        if source not in by_source:
            by_source[source] = 0
        by_source[source] += 1
    
    print(f"\nTotal results: {len(results)}")
    print("\nBreakdown by source:")
    for source, count in by_source.items():
        print(f"  {source}: {count}")
    
    print(f"\nUnsplash present: {'YES' if 'Unsplash' in by_source else 'NO'}")
else:
    print(f"Error: {response.text}")

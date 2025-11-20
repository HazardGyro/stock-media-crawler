import requests
import json

url = "http://localhost:8000/search"
data = {
    "query": "nature",
    "media_type": "image",
    "limit": 30
}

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
    
    print(f"Total results: {len(results)}")
    print("\nBreakdown by source:")
    for source, count in by_source.items():
        print(f"  {source}: {count}")
    
    print(f"\nUnsplash present: {'YES' if 'Unsplash' in by_source else 'NO'}")
    
    # Save detailed results
    with open("api_response.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("\nFull response saved to api_response.json")
else:
    print(f"Error: {response.status_code}")
    print(response.text)

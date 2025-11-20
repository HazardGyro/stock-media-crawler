import requests
import json

url = "http://localhost:8000/search"
data = {
    "query": "nature",
    "media_type": "image",
    "limit": 100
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
    for source, count in sorted(by_source.items()):
        print(f"  {source}: {count}")
    
    print(f"\nAll sources present: {len(by_source) == 3}")
    
    # Show quality distribution
    print(f"\nQuality score distribution:")
    for source in sorted(by_source.keys()):
        source_items = [r for r in results if r["source"] == source]
        scores = [r.get("quality_score", 0) for r in source_items]
        avg_score = sum(scores) / len(scores) if scores else 0
        print(f"  {source} avg: {avg_score:.1f}")
else:
    print(f"Error: {response.text}")

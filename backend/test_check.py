import sys
import asyncio
import json

# Must be set before any other asyncio code
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from models.media import MediaType
from services.crawler_service_fast import FastCrawlerService

async def test_search():
    crawler = FastCrawlerService()
    
    results = await crawler.search_all("nature", MediaType.IMAGE)
    
    # Group by source
    by_source = {}
    for item in results:
        source = item.source
        if source not in by_source:
            by_source[source] = []
        by_source[source].append(item)
    
    # Write results to file
    with open("search_results.json", "w") as f:
        result_data = {
            "total": len(results),
            "by_source": {source: len(items) for source, items in by_source.items()},
            "has_unsplash": "Unsplash" in by_source
        }
        json.dump(result_data, f, indent=2)
    
    with open("search_log.txt", "w") as f:
        f.write(f"Total results: {len(results)}\n\n")
        f.write("Results by source:\n")
        for source, items in by_source.items():
            f.write(f"  {source}: {len(items)} results\n")
        f.write(f"\nUnsplash found: {'YES' if 'Unsplash' in by_source else 'NO'}\n")
    
    print("Test complete. Check search_results.json and search_log.txt")

if __name__ == "__main__":
    asyncio.run(test_search())

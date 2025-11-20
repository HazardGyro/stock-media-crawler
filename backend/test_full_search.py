import sys
import asyncio

# Must be set before any other asyncio code
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from models.media import MediaType
from services.crawler_service_fast import FastCrawlerService

async def test_search():
    print("=" * 60)
    print("FULL INTEGRATION TEST")
    print("=" * 60)
    
    crawler = FastCrawlerService()
    
    print("\nTesting IMAGE search for 'nature'...")
    print("-" * 60)
    
    results = await crawler.search_all("nature", MediaType.IMAGE)
    
    print(f"\nTotal results: {len(results)}")
    
    # Group by source
    by_source = {}
    for item in results:
        source = item.source
        if source not in by_source:
            by_source[source] = []
        by_source[source].append(item)
    
    print("\nResults by source:")
    for source, items in by_source.items():
        print(f"  {source}: {len(items)} results")
        if items:
            print(f"    Example: {items[0].title[:50]}...")
    
    if "Unsplash" not in by_source:
        print("\nWARNING: No Unsplash results found!")
    else:
        print(f"\nUnsplash is working! {len(by_source['Unsplash'])} results")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    asyncio.run(test_search())

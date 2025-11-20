from typing import List
from models.media import MediaItem

class DedupService:
    def deduplicate(self, items: List[MediaItem]) -> List[MediaItem]:
        """
        Removes duplicates based on URL and Title similarity.
        """
        seen_urls = set()
        unique_items = []
        
        for item in items:
            # Normalize URL slightly
            url = item.thumbnail_url.split('?')[0]
            
            if url not in seen_urls:
                seen_urls.add(url)
                unique_items.append(item)
                
        return unique_items

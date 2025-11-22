import httpx
import csv
from typing import List
from io import StringIO
from models.media import MediaItem, MediaType

class FreePDService:
    """
    Service to fetch and search FreePD.com's public domain music library.
    No API key required - all music is CC0 licensed.
    """
    
    def __init__(self):
        self.catalog_url = "https://freepd.com/agent/pieces.txt"
        self.music_base_url = "https://freepd.com/music/"
        self.catalog_cache = None
    
    async def _fetch_catalog(self, client: httpx.AsyncClient) -> List[dict]:
        """Fetch and parse the FreePD catalog CSV"""
        if self.catalog_cache:
            return self.catalog_cache
        
        try:
            print("Fetching FreePD music catalog...")
            response = await client.get(self.catalog_url, timeout=30.0)
            response.raise_for_status()
            
            # Parse CSV
            csv_data = StringIO(response.text)
            reader = csv.DictReader(csv_data)
            catalog = list(reader)
            
            self.catalog_cache = catalog
            print(f"Loaded {len(catalog)} tracks from FreePD")
            return catalog
            
        except Exception as e:
            print(f"Error fetching FreePD catalog: {e}")
            return []
    
    async def search(self, query: str, limit: int = 20) -> List[MediaItem]:
        """Search FreePD catalog for music matching the query"""
        results = []
        
        async with httpx.AsyncClient() as client:
            catalog = await self._fetch_catalog(client)
            
            if not catalog:
                return results
            
            query_lower = query.lower()
            
            # Search through catalog
            for track in catalog:
                # Search in title, artist, genre, comments
                title = track.get('Title', '').lower()
                artist = track.get('Artist', '').lower()
                genre1 = track.get('Genre 1', '').lower()
                genre2 = track.get('Genre 2', '').lower()
                comments = track.get('Comments', '').lower()
                
                if (query_lower in title or 
                    query_lower in artist or 
                    query_lower in genre1 or 
                    query_lower in genre2 or 
                    query_lower in comments):
                    
                    filename = track.get('Filename', '')
                    if not filename:
                        continue
                    
                    # Parse duration (in seconds)
                    try:
                        duration = int(float(track.get('Length (Seconds)', 0)))
                    except:
                        duration = 0
                    
                    # Build audio URL
                    audio_url = self.music_base_url + filename
                    
                    results.append(MediaItem(
                        id=f"freepd-{filename}",
                        title=track.get('Title', 'Untitled'),
                        url=audio_url,  # Direct MP3 download URL
                        thumbnail_url="",  # No thumbnails for audio
                        audio_url=audio_url,
                        source="FreePD",
                        media_type=MediaType.MUSIC,
                        artist=track.get('Artist', 'Unknown'),
                        duration=duration,
                        # FreePD doesn't have likes/downloads/views
                        likes=0,
                        downloads=0,
                        views=0
                    ))
                    
                    if len(results) >= limit:
                        break
        
        print(f"FreePD search for '{query}' returned {len(results)} results")
        return results

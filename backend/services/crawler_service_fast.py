import httpx
import asyncio
from typing import List
from models.media import MediaItem, MediaType
import os
from dotenv import load_dotenv


load_dotenv()

class FastCrawlerService:
    """
    Fast crawler using official APIs instead of Selenium.
    Get free API keys from:
    - Pexels: https://www.pexels.com/api/
    - Pixabay: https://pixabay.com/api/docs/
    - Unsplash: https://unsplash.com/developers
    """
    
    def __init__(self):
        self.pexels_api_key = os.getenv("PEXELS_API_KEY", "")
        self.pixabay_api_key = os.getenv("PIXABAY_API_KEY", "")
        self.unsplash_api_key = os.getenv("UNSPLASH_ACCESS_KEY", "")

        
        # Debug: Show which APIs are configured
        print("API Keys Status:")
        print(f"  Pexels: {'Configured' if self.pexels_api_key else 'Missing'}")
        print(f"  Pixabay: {'Configured' if self.pixabay_api_key else 'Missing'}")
        print(f"  Unsplash: {'Configured' if self.unsplash_api_key else 'Missing'}")

        
    async def search_all(self, query: str, media_type: MediaType) -> List[MediaItem]:
        """Search all sources concurrently for maximum speed"""
        async with httpx.AsyncClient(timeout=10.0) as client:
            tasks = []
            
            # Route to appropriate search methods based on media type
            if media_type == MediaType.IMAGE:
                if self.pexels_api_key:
                    tasks.append(self._search_pexels(client, query, media_type))
                if self.pixabay_api_key:
                    tasks.append(self._search_pixabay(client, query, media_type))
                if self.unsplash_api_key:
                    tasks.append(self._search_unsplash(client, query))
            elif media_type == MediaType.VIDEO:
                if self.pexels_api_key:
                    tasks.append(self._search_pexels(client, query, media_type))
                if self.pixabay_api_key:
                    tasks.append(self._search_pixabay(client, query, media_type))

                
            # Run all searches concurrently
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Flatten results and filter out errors
            all_results = []
            for result in results:
                if isinstance(result, list):
                    all_results.extend(result)
                elif isinstance(result, Exception):
                    print(f"Search error: {result}")
                    
            return all_results
    
    async def _search_pexels(self, client: httpx.AsyncClient, query: str, media_type: MediaType) -> List[MediaItem]:
        """Search Pexels API"""
        results = []
        try:
            if media_type == MediaType.VIDEO:
                url = "https://api.pexels.com/videos/search"
            else:
                url = "https://api.pexels.com/v1/search"
                
            headers = {"Authorization": self.pexels_api_key}
            params = {"query": query, "per_page": 15}
            
            response = await client.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            if media_type == MediaType.VIDEO:
                for idx, video in enumerate(data.get("videos", [])):
                    video_files = video.get("video_files", [])
                    if video_files:
                        results.append(MediaItem(
                            id=f"pexels-video-{video['id']}",
                            title=query,
                            url=video_files[0]["link"],
                            thumbnail_url=video.get("image", ""),
                            source="Pexels",
                            media_type=MediaType.VIDEO
                        ))
            else:
                for idx, photo in enumerate(data.get("photos", [])):
                    # Pexels doesn't provide likes/downloads, use position as quality indicator
                    # First result = highest quality score
                    position_score = 1000 - (idx * 50)  # 1000, 950, 900, etc.
                    results.append(MediaItem(
                        id=f"pexels-{photo['id']}",
                        title=photo.get("alt", query),
                        url=photo["src"]["original"],
                        thumbnail_url=photo["src"]["medium"],
                        source="Pexels",
                        media_type=MediaType.IMAGE,
                        views=position_score  # Use views field for position score
                    ))
                    
            print(f"Pexels returned {len(results)} results")
        except Exception as e:
            print(f"Pexels API Error: {e}")
        return results
    
    async def _search_pixabay(self, client: httpx.AsyncClient, query: str, media_type: MediaType) -> List[MediaItem]:
        """Search Pixabay API"""
        results = []
        try:
            if media_type == MediaType.VIDEO:
                url = "https://pixabay.com/api/videos/"
            else:
                url = "https://pixabay.com/api/"
                
            params = {
                "key": self.pixabay_api_key,
                "q": query,
                "per_page": 15,
                "safesearch": "true"
            }
            
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if media_type == MediaType.VIDEO:
                for video in data.get("hits", []):
                    videos = video.get("videos", {})
                    medium = videos.get("medium", {})
                    if medium:
                        results.append(MediaItem(
                            id=f"pixabay-video-{video['id']}",
                            title=video.get("tags", query),
                            url=medium.get("url", ""),
                            thumbnail_url=video.get("userImageURL", ""),
                            source="Pixabay",
                            media_type=MediaType.VIDEO
                        ))
            else:
                for hit in data.get("hits", []):
                    results.append(MediaItem(
                        id=f"pixabay-{hit['id']}",
                        title=hit.get("tags", query),
                        url=hit["largeImageURL"],
                        thumbnail_url=hit["webformatURL"],
                        source="Pixabay",
                        media_type=MediaType.IMAGE,
                        likes=hit.get("likes", 0),
                        downloads=hit.get("downloads", 0),
                        views=hit.get("views", 0)
                    ))
                    
            print(f"Pixabay returned {len(results)} results")
        except Exception as e:
            print(f"Pixabay API Error: {e}")
        return results
    
    async def _search_unsplash(self, client: httpx.AsyncClient, query: str) -> List[MediaItem]:
        """Search Unsplash API"""
        print(f"ENTERING _search_unsplash for '{query}'")
        print(f"   Key available: {'YES' if self.unsplash_api_key else 'NO'}")
        print(f"   Key (first 20 chars): {self.unsplash_api_key[:20] if self.unsplash_api_key else 'N/A'}")
        results = []
        try:
            url = "https://api.unsplash.com/search/photos"
            headers = {"Authorization": f"Client-ID {self.unsplash_api_key}"}
            params = {"query": query, "per_page": 15}
            
            print(f"Calling Unsplash API for '{query}'...")
            print(f"URL: {url}")
            print(f"Params: {params}")
            
            response = await client.get(url, headers=headers, params=params)
            
            # Log response status
            print(f"Unsplash response status: {response.status_code}")
            
            if response.status_code != 200:
                print(f"Unsplash API Error: Status {response.status_code}")
                error_text = response.text[:500] if response.text else "No error message"
                print(f"Response: {error_text}")
                return results
            
            response.raise_for_status()
            data = response.json()
            
            print(f"Unsplash API response received. Results count: {len(data.get('results', []))}")
            
            for photo in data.get("results", []):
                results.append(MediaItem(
                    id=f"unsplash-{photo['id']}",
                    title=photo.get("alt_description", query),
                    url=photo["urls"]["full"],
                    thumbnail_url=photo["urls"]["small"],
                    source="Unsplash",
                    media_type=MediaType.IMAGE,
                    likes=photo.get("likes", 0)
                ))
                
            print(f"Unsplash returned {len(results)} results")
        except httpx.HTTPStatusError as e:
            print(f"Unsplash HTTP Error: {e.response.status_code} - {e.response.text[:200]}")
        except httpx.RequestError as e:
            print(f"Unsplash Request Error: {type(e).__name__}: {e}")
        except Exception as e:
            print(f"Unsplash Unexpected Error: {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
        
        print(f"Returning {len(results)} Unsplash results")
        return results


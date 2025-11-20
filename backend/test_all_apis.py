import httpx
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_all_apis():
    pexels_key = os.getenv("PEXELS_API_KEY", "")
    pixabay_key = os.getenv("PIXABAY_API_KEY", "")
    unsplash_key = os.getenv("UNSPLASH_ACCESS_KEY", "")
    
    print("=" * 60)
    print("API KEYS STATUS")
    print("=" * 60)
    print(f"Pexels:   {pexels_key[:20] + '...' if pexels_key else 'MISSING'}")
    print(f"Pixabay:  {pixabay_key[:20] + '...' if pixabay_key else 'MISSING'}")
    print(f"Unsplash: {unsplash_key[:20] + '...' if unsplash_key else 'MISSING'}")
    print("=" * 60)
    print()
    
    results = {"pexels": False, "pixabay": False, "unsplash": False}
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        # Test Pexels
        if pexels_key:
            print("Testing PEXELS...")
            try:
                url = "https://api.pexels.com/v1/search"
                headers = {"Authorization": pexels_key}
                params = {"query": "test", "per_page": 5}
                
                response = await client.get(url, headers=headers, params=params)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    count = len(data.get('photos', []))
                    print(f"   SUCCESS! Found {count} photos")
                    results["pexels"] = True
                else:
                    print(f"   ERROR: {response.text[:200]}")
            except Exception as e:
                print(f"   Exception: {e}")
            print()
        
        # Test Pixabay
        if pixabay_key:
            print("Testing PIXABAY...")
            try:
                url = "https://pixabay.com/api/"
                params = {"key": pixabay_key, "q": "test", "per_page": 5}
                
                response = await client.get(url, params=params)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    count = len(data.get('hits', []))
                    print(f"   SUCCESS! Found {count} images")
                    results["pixabay"] = True
                else:
                    print(f"   ERROR: {response.text[:200]}")
            except Exception as e:
                print(f"   Exception: {e}")
            print()
        
        # Test Unsplash
        if unsplash_key:
            print("Testing UNSPLASH...")
            try:
                url = "https://api.unsplash.com/search/photos"
                headers = {"Authorization": f"Client-ID {unsplash_key}"}
                params = {"query": "test", "per_page": 5}
                
                response = await client.get(url, headers=headers, params=params)
                print(f"   Status: {response.status_code}")
                
                if response.status_code == 200:
                    data = response.json()
                    count = len(data.get('results', []))
                    print(f"   SUCCESS! Found {count} photos")
                    results["unsplash"] = True
                else:
                    print(f"   ERROR: {response.text[:200]}")
            except Exception as e:
                print(f"   Exception: {e}")
            print()
    
    print("=" * 60)
    print(f"FINAL STATUS: Pexels={'OK' if results['pexels'] else 'FAIL'} | Pixabay={'OK' if results['pixabay'] else 'FAIL'} | Unsplash={'OK' if results['unsplash'] else 'FAIL'}")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_all_apis())

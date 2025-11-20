import httpx
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_unsplash():
    api_key = os.getenv("UNSPLASH_ACCESS_KEY", "")
    
    print(f"Testing Unsplash API...")
    print(f"API Key loaded: {api_key[:20]}..." if api_key else "❌ NO API KEY FOUND")
    
    if not api_key:
        print("\n❌ UNSPLASH_ACCESS_KEY not found in .env file!")
        return
    
    url = "https://api.unsplash.com/search/photos"
    headers = {"Authorization": f"Client-ID {api_key}"}
    params = {"query": "test", "per_page": 5}
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            print(f"\nCalling: {url}")
            print(f"Headers: Authorization: Client-ID {api_key[:20]}...")
            
            response = await client.get(url, headers=headers, params=params)
            
            print(f"\nResponse Status: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"\n✅ SUCCESS!")
                print(f"Total results: {data.get('total', 0)}")
                print(f"Results returned: {len(data.get('results', []))}")
                
                if data.get('results'):
                    photo = data['results'][0]
                    print(f"\nFirst photo:")
                    print(f"  ID: {photo['id']}")
                    print(f"  Description: {photo.get('alt_description', 'N/A')}")
                    print(f"  URL: {photo['urls']['small']}")
            else:
                print(f"\n❌ ERROR!")
                print(f"Response: {response.text}")
                
        except Exception as e:
            print(f"\n❌ Exception: {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_unsplash())

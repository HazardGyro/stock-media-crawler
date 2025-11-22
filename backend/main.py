import sys
import asyncio

# Must be set before any other asyncio code
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from models.media import MediaItem, SearchRequest, MediaType
from services.ai_service import AIService
from services.crawler_service_fast import FastCrawlerService
from services.dedup_service import DedupService
import uvicorn
import os

app = FastAPI(title="AI Stock Media Search")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services
ai_service = AIService()
crawler_service = FastCrawlerService()
dedup_service = DedupService()

@app.get("/")
def read_root():
    return {"message": "AI Stock Media Search API is running"}

@app.get("/suggestions")
async def get_suggestions(query: str):
    return ai_service.get_suggestions(query)

@app.post("/search", response_model=List[MediaItem])
async def search_media(request: SearchRequest):
    log_file = "search_debug.txt"
    
    def log(msg):
        print(msg)
        with open(log_file, "a") as f:
            f.write(msg + "\n")
    
    log(f"\n{'='*60}")
    log(f"NEW SEARCH REQUEST")
    log(f"Query: {request.query}")
    log(f"Media type: {request.media_type}")
    log(f"Limit: {request.limit}")
    
    # Search all sources concurrently (FAST!)
    all_results = await crawler_service.search_all(request.query, request.media_type)
    
    log(f"\n=== BEFORE DEDUP ===")
    log(f"Total results: {len(all_results)}")
    # Count by source before dedup
    by_source_before = {}
    for item in all_results:
        by_source_before[item.source] = by_source_before.get(item.source, 0) + 1
    for source, count in by_source_before.items():
        log(f"  {source}: {count}")
    
    # Deduplicate
    unique_results = dedup_service.deduplicate(all_results)
    
    log(f"\n=== AFTER DEDUP ===")
    log(f"Total unique results: {len(unique_results)}")
    # Count by source after dedup
    by_source_after = {}
    for item in unique_results:
        by_source_after[item.source] = by_source_after.get(item.source, 0) + 1
    for source, count in by_source_after.items():
        log(f"  {source}: {count}")
    
    # Calculate quality scores for all results
    log(f"\n=== CALCULATING QUALITY SCORES ===")
    
    for item in unique_results:
        # Normalize and weight different metrics
        # Weights: views(40%), downloads(30%), likes(30%)
        
        likes_score = (item.likes or 0) * 0.3
        downloads_score = (item.downloads or 0) * 0.1  # Downloads are usually higher numbers
        views_score = (item.views or 0) * 0.001  # Views are much higher, scale down
        
        # Combined quality score
        item.quality_score = likes_score + downloads_score + views_score
        
    log(f"Quality scores calculated for {len(unique_results)} items")
    
    # Sort by quality score (highest first)
    sorted_results = sorted(unique_results, key=lambda x: x.quality_score or 0, reverse=True)
    
    log(f"\n=== AFTER QUALITY SORT ===")
    log(f"Top 5 results by quality:")
    for i, item in enumerate(sorted_results[:5]):
        log(f"  #{i+1}: {item.source} - Score: {item.quality_score:.1f} (L:{item.likes}, D:{item.downloads}, V:{item.views})")
    
    # Apply limit if specified
    final_results = sorted_results[:request.limit] if request.limit else sorted_results
    
    log(f"\n=== FINAL RESULTS (limit={request.limit}) ===")
    log(f"Returning: {len(final_results)} results")
    # Count by source after limit
    by_source_final = {}
    for item in final_results:
        by_source_final[item.source] = by_source_final.get(item.source, 0) + 1
    for source, count in by_source_final.items():
        log(f"  {source}: {count}")
    log("=" * 60)
    
    return final_results

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

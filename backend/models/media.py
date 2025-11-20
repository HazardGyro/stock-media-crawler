from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class MediaType(str, Enum):
    IMAGE = "image"
    VIDEO = "video"

class MediaItem(BaseModel):
    id: str
    title: str
    url: str  # The full resolution URL or page URL
    thumbnail_url: str
    source: str  # pexels, pixabay, unsplash
    media_type: MediaType
    width: Optional[int] = None
    height: Optional[int] = None
    duration: Optional[int] = None  # For videos, in seconds
    
    # Quality metrics for sorting
    likes: Optional[int] = None
    downloads: Optional[int] = None
    views: Optional[int] = None
    quality_score: Optional[float] = None

class SearchRequest(BaseModel):
    query: str
    media_type: MediaType = MediaType.IMAGE
    limit: int = 30

from pydantic import BaseModel
from typing import List

class SearchResultItem(BaseModel):
    start: float
    end: float
    score: float
    type: str
    video_id: str | None = None

class SearchResponse(BaseModel):
    results: List[SearchResultItem]
    count: int

class UploadResponse(BaseModel):
    status: str
    video_id: str
    frames_processed: int

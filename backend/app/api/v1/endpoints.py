from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from app.services.search_service import search_service
from app.schemas.request import SearchQuery
from app.schemas.response import SearchResponse, UploadResponse
import uuid

router = APIRouter()

@router.post("/upload", response_model=UploadResponse)
async def upload_video(file: UploadFile = File(...)):
    """
    Upload a video file to be indexed.
    Returns a video_id to be used for search.
    """
    if not file.filename.endswith((".mp4", ".mov", ".avi")):
        raise HTTPException(status_code=400, detail="Invalid file format. Only video files allowed.")
    
    # Generate a unique ID for this video
    video_id = str(uuid.uuid4())
    
    try:
        result = await search_service.process_video(file, video_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search", response_model=SearchResponse)
async def search_video(query: SearchQuery):
    """
    Search for a semantic concept in a processed video.
    """
    try:
        results = search_service.search(query.query, query.video_id)
        return {"results": results, "count": len(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

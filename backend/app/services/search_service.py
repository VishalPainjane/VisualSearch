import uuid
import shutil
import torch
import os
from pathlib import Path
from typing import List, Optional
from app.core.config import settings
from app.ml_engine.ingestion import ingestion_engine
from app.ml_engine.inference import inference_engine

class SearchService:
    def __init__(self):
        # In-memory storage for MVP (VideoID -> Vectors)
        # In production, use FAISS index on disk + SQL DB
        self.video_store = {} 

    async def process_video(self, file, video_id: str):
        file_location = settings.UPLOAD_DIR / f"{video_id}.mp4"
        
        # Save file
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Process
        vectors = ingestion_engine.process_video(str(file_location), video_id)
        
        # Store in memory
        self.video_store[video_id] = vectors
        
        return {"status": "success", "video_id": video_id, "frames_processed": len(vectors["visual_timestamps"])}

    def search(self, query: str, video_id: Optional[str] = None):
        results = []
        
        if video_id:
            # Search specific video
            if video_id in self.video_store:
                data = self.video_store[video_id]
                results = inference_engine.search(
                    query, 
                    data["visual_index"], 
                    data["visual_timestamps"],
                    data["audio_index"], 
                    data["audio_timestamps"]
                )
        else:
            # Search all videos (not optimized for MVP, but loop works)
            for vid, data in self.video_store.items():
                vid_results = inference_engine.search(
                    query, 
                    data["visual_index"], 
                    data["visual_timestamps"],
                    data["audio_index"], 
                    data["audio_timestamps"]
                )
                for res in vid_results:
                    res["video_id"] = vid
                results.extend(vid_results)
            
            # Re-sort all results
            results.sort(key=lambda x: x["score"], reverse=True)
            results = results[:10]
            
        return results

search_service = SearchService()

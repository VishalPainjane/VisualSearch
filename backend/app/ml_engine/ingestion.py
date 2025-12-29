import cv2
import os
import torch
import numpy as np
from pathlib import Path
from PIL import Image
from app.core.config import settings
from app.ml_engine.loader import loader

class IngestionEngine:
    def __init__(self):
        self.device = loader.device
        self.model = loader.model
        self.processor = loader.processor

    def process_video(self, video_path: str, video_id: str):
        """
        Main pipeline (Vision Only - SOTA): 
        1. Extract frames at 4 FPS
        2. Batch Encode with SigLIP -> Save Vectors
        """
        frames_dir = settings.FRAMES_DIR / video_id
        os.makedirs(frames_dir, exist_ok=True)

        print(f"Processing frames for {video_id} (Vision Only)...")
        visual_vectors = []
        timestamps = []
        
        cap = cv2.VideoCapture(str(video_path))
        fps = cap.get(cv2.CAP_PROP_FPS)
        
        # Calculate interval to get exactly settings.FPS (e.g., 4 fps)
        # If video is 24fps, we need every 6th frame.
        frame_interval = max(1, int(fps / settings.FPS))
        
        count = 0
        frame_id = 0
        
        batch_images = []
        batch_timestamps = []
        BATCH_SIZE = 16
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
                
            if count % frame_interval == 0:
                # Timestamp in seconds
                current_time = count / fps
                
                # Convert BGR (OpenCV) to RGB (PIL)
                image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                
                # Add to batch
                batch_images.append(image)
                batch_timestamps.append(current_time)
                
                # Process batch if full
                if len(batch_images) >= BATCH_SIZE:
                    self._process_batch(batch_images, batch_timestamps, visual_vectors, timestamps)
                    batch_images = []
                    batch_timestamps = []
            
            count += 1
        
        # Process remaining frames
        if batch_images:
            self._process_batch(batch_images, batch_timestamps, visual_vectors, timestamps)
        
        cap.release()
        
        # Stack all frame vectors
        if visual_vectors:
            visual_index = torch.cat(visual_vectors).float()
            # Normalize vectors for Cosine Similarity
            visual_index /= visual_index.norm(dim=-1, keepdim=True)
        else:
            visual_index = torch.empty(0)

        # Return empty audio index to maintain interface compatibility
        return {
            "visual_index": visual_index,
            "visual_timestamps": timestamps,
            "audio_index": torch.empty(0),
            "audio_timestamps": []
        }

    def _process_batch(self, images, times, vector_list, time_list):
        # SigLIP Processing
        with torch.no_grad():
            inputs = self.processor(images=images, return_tensors="pt").to(self.device)
            image_features = self.model.get_image_features(**inputs)
            # We don't normalize here yet, but we can. SigLIP features are not strictly normalized by default output.
            # But for cosine similarity, we will normalize the whole index at the end.
            
            vector_list.append(image_features.cpu())
            time_list.extend(times)

ingestion_engine = IngestionEngine()
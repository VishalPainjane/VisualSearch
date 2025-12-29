import os
from pathlib import Path

class Settings:
    PROJECT_NAME: str = "Semantic Video Search"
    API_V1_STR: str = "/api/v1"
    
    # Base paths
    BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
    DATA_DIR = BASE_DIR / "data"
    UPLOAD_DIR = DATA_DIR / "uploads"
    FRAMES_DIR = DATA_DIR / "frames"
    INDICES_DIR = DATA_DIR / "indices"
    
    # Model settings
    # Google SigLIP So400m
    MODEL_ID: str = "google/siglip-so400m-patch14-384"
    
    # Search settings
    # 4 Frames Per Second
    FPS: int = 4
    # Threshold for Sigmoid probability (0-1)
    SEARCH_THRESHOLD: float = 0.15

    def __init__(self):
        # Ensure directories exist
        os.makedirs(self.UPLOAD_DIR, exist_ok=True)
        os.makedirs(self.FRAMES_DIR, exist_ok=True)
        os.makedirs(self.INDICES_DIR, exist_ok=True)

settings = Settings()
import torch
from transformers import SiglipProcessor, SiglipModel
from app.core.config import settings

class ModelLoader:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelLoader, cls).__new__(cls)
            cls._instance.device = "cuda" if torch.cuda.is_available() else "cpu"
            print(f"Loading SigLIP model on {cls._instance.device}...")
            
            try:
                cls._instance.model = SiglipModel.from_pretrained(settings.MODEL_ID).to(cls._instance.device)
                cls._instance.processor = SiglipProcessor.from_pretrained(settings.MODEL_ID)
                print("SigLIP loaded successfully.")
            except Exception as e:
                print(f"Error loading model: {e}")
                raise e
            
        return cls._instance

loader = ModelLoader()
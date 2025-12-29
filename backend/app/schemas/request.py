from pydantic import BaseModel

class SearchQuery(BaseModel):
    query: str
    video_id: str | None = None
    limit: int = 10

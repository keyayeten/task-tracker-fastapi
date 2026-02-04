from pydantic import BaseModel
from datetime import datetime


class CommentResponse(BaseModel):
    id: int
    task_id: int
    author_id: int
    text: str
    created_at: datetime

    class Config:
        from_attributes = True

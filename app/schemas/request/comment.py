from pydantic import BaseModel, Field


class CommentCreate(BaseModel):
    author_id: int
    text: str = Field(..., min_length=1, max_length=2000)


class CommentUpdate(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)

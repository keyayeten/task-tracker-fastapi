from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Comment:
    id: Optional[int]
    task_id: int
    author_id: int
    text: str
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if not self.text.strip():
            raise ValueError("Comment text cannot be empty")

        if len(self.text.strip()) > 2000:
            raise ValueError("Comment text is too long (max 2000 characters)")

    def edit_text(self, new_text: str) -> None:
        if not new_text.strip():
            raise ValueError("Comment text cannot be empty")

        if len(new_text.strip()) > 2000:
            raise ValueError("Comment text is too long (max 2000 characters)")

        self.text = new_text.strip()

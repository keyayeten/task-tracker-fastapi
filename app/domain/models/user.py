from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    id: Optional[int]
    email: str
    created_at: Optional[datetime] = None

    def __post_init__(self):
        if self.email and not self._is_valid_email(self.email):
            raise ValueError("Invalid email format")

    @staticmethod
    def _is_valid_email(email: str) -> bool:
        return "@" in email and "." in email

    def get_domain(self) -> str:
        if "@" in self.email:
            return self.email.split("@")[1]
        return ""

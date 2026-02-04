from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import relationship
from app.core.database import Base


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    authored_tasks = relationship(
        "TaskModel",
        foreign_keys="TaskModel.author_id",
        back_populates="author",
        lazy="selectin",
        cascade="all, delete-orphan"
    )

    assigned_tasks = relationship(
        "TaskModel",
        foreign_keys="TaskModel.assignee_id",
        back_populates="assignee",
        lazy="selectin"
    )

    comments = relationship(
        "CommentModel",
        back_populates="author",
        lazy="selectin",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"

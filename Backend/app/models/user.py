from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.db.base import Base

class User(Base):
    __tablename__ = "users"
    
    id:Mapped[int] = mapped_column (
        primary_key=True,
        index=True
    )
    
    email:Mapped[str] = mapped_column (
        String,
        unique=True,
        nullable=False
    )
    
    hashed_password:Mapped[str] = mapped_column (
        String,
        nullable=False
    )
    
    name:Mapped[str] = mapped_column(
        String,
        nullable=False
    )
    
    is_active: Mapped[bool] = mapped_column(
    default=True
)
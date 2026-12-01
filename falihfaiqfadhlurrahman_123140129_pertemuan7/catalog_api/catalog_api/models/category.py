from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Model ORM untuk tabel categories (Parent dari Product)."""

    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Relasi One-to-Many ke tabel products
    products = relationship('Product', back_populates='category', lazy='selectin')

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"
from sqlalchemy import Column, String, Float, Integer, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Product(BaseModel):
    """Model ORM untuk tabel products yang berelasi dengan Category."""

    __tablename__ = 'products'

    name = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    sku = Column(String(50), unique=True, nullable=False)
    stock = Column(Integer, default=0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    # Foreign Key menuju categories.id
    category_id = Column(
        Integer,
        ForeignKey('categories.id', ondelete='RESTRICT'),
        nullable=False,
        index=True,
    )

    # Relasi Many-to-One ke Category
    category = relationship('Category', back_populates='products', lazy='joined')

    def __repr__(self):
        return f"<Product(name='{self.name}', sku='{self.sku}', category_id={self.category_id})>"
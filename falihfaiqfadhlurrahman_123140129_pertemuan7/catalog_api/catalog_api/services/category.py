from typing import List, Optional
from ..models.category import Category


class CategoryService:
    """Service layer untuk logika bisnis entitas Category."""

    @staticmethod
    def get_all_categories(dbsession) -> List[Category]:
        return (
            dbsession.query(Category)
            .filter(Category.is_active == True)
            .order_by(Category.id.asc())
            .all()
        )

    @staticmethod
    def get_category_by_id(dbsession, category_id: int) -> Optional[Category]:
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name: str) -> Optional[Category]:
        return dbsession.query(Category).filter(Category.name == name).first()

    @staticmethod
    def create_category(dbsession, data: dict) -> Category:
        category = Category(**data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category: Category, update_data: dict) -> Category:
        for field, value in update_data.items():
            setattr(category, field, value)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category: Category) -> None:
        """Soft delete kategori jika tidak ada produk aktif yang terhubung."""
        active_products = [p for p in category.products if p.is_active]
        if active_products:
            raise ValueError(
                'Kategori tidak dapat dihapus karena masih memiliki produk aktif.'
            )
        category.is_active = False
        dbsession.add(category)
        dbsession.flush()
from sqlalchemy.orm import Session
from app.repositories import catalog_repository


def list_products(db: Session, category: str | None = None):
    return catalog_repository.list_products(db, category)


def get_product_by_slug(db: Session, slug: str):
    return catalog_repository.get_product_by_slug(db, slug)

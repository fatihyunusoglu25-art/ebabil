from sqlalchemy.orm import Session
from app.models import Product, Category


def get_category_by_name(db: Session, name: str):
    return db.query(Category).filter(Category.name == name).first()


def list_products(db: Session, category: str | None = None):
    query = db.query(Product).filter(Product.is_active == True)  # noqa: E712
    if category:
        query = query.join(Product.category).filter(Category.name == category)
    return query.order_by(Product.display_order.asc(), Product.created_at.desc()).all()


def get_product_by_slug(db: Session, slug: str):
    return db.query(Product).filter(Product.slug == slug, Product.is_active == True).first()  # noqa: E712

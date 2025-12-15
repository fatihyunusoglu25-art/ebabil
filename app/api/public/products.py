from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import catalog_service
from app.schemas import ProductListItem, ProductDetail

router = APIRouter()


@router.get("", summary="Kategoriye göre ürün listesi", response_model=dict)
def list_products(category: str | None = None, db: Session = Depends(get_db)):
    if category and category not in {"cuzdan", "kartlik", "koltuk-alti-silah-kilifi"}:
        raise HTTPException(status_code=400, detail="invalid_category")
    products = catalog_service.list_products(db, category)
    items = [
        ProductListItem(
            id=str(p.id),
            name=p.name,
            slug=p.slug,
            price=float(p.price),
            hero_image=p.images[0].url if p.images else None,
            category=p.category.name,
        )
        for p in products
    ]
    return {"items": items}


@router.get("/{slug}", summary="Ürün detay", response_model=ProductDetail)
def get_product(slug: str, db: Session = Depends(get_db)):
    product = catalog_service.get_product_by_slug(db, slug)
    if not product:
        raise HTTPException(status_code=404, detail="not_found")
    return ProductDetail(
        id=str(product.id),
        name=product.name,
        slug=product.slug,
        price=float(product.price),
        lead_time="Sipariş üzerine hazırlanır · 10–14 gün",
        images=[
            {"url": img.url, "alt": img.alt_text, "sort_order": img.sort_order} for img in product.images
        ],
        short_story=product.short_story,
        leather_type=product.leather_type,
        dimensions=product.dimensions,
        usage=product.usage,
        care=product.care,
        category=product.category.name,
    )

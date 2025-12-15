from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import Product, ProductImage, Category
from app.core.auth import get_current_admin
from app.core.csrf import csrf_protect
from app.utils.validation import ensure_positive, validate_length
from app.core.audit import log_action

router = APIRouter(dependencies=[Depends(get_current_admin)])


@router.post("", summary="Admin ürün oluştur")
def create_product(payload: dict, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    if not payload.get("name") or not payload.get("category"):
        raise HTTPException(status_code=400, detail="validation_error")
    validate_length(payload["name"], "name", 1, 200)
    ensure_positive(payload.get("price", 0), "price")
    category = db.query(Category).filter(Category.name == payload["category"]).first()
    if not category:
        raise HTTPException(status_code=400, detail="invalid_category")
    product = Product(
        name=payload["name"],
        category=category,
        slug=payload.get("slug") or payload["name"].lower().replace(" ", "-"),
        price=payload.get("price", 0),
        short_story=payload.get("short_story"),
        leather_type=payload.get("leather_type"),
        dimensions=payload.get("dimensions"),
        usage=payload.get("usage"),
        care=payload.get("care"),
        is_active=payload.get("is_active", True),
        display_order=payload.get("display_order", 0),
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    log_action(db, admin, "create", "product", str(product.id), {"name": product.name})
    images = payload.get("images") or []
    for idx, img in enumerate(images):
        db.add(
            ProductImage(
                product=product,
                url=img.get("url"),
                alt_text=img.get("alt"),
                sort_order=img.get("sort_order", idx),
            )
        )
    db.commit()
    db.refresh(product)
    return {"id": str(product.id)}


@router.patch("/{product_id}", summary="Admin ürün güncelle")
def update_product(product_id: str, payload: dict, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="not_found")
    for field in ["name", "price", "short_story", "leather_type", "dimensions", "usage", "care", "is_active", "display_order"]:
        if field in payload:
            if field == "name":
                validate_length(payload[field], "name", 1, 200)
            if field == "price":
                ensure_positive(payload[field], "price")
            setattr(product, field, payload[field])
    db.commit()
    db.refresh(product)
    log_action(db, admin, "update", "product", str(product.id), {"fields": list(payload.keys())})
    return {"id": product_id, "updated": True}


@router.delete("/{product_id}", summary="Admin ürün sil")
def delete_product(product_id: str, db: Session = Depends(get_db), _=Depends(csrf_protect), admin=Depends(get_current_admin)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="not_found")
    db.delete(product)
    db.commit()
    log_action(db, admin, "delete", "product", str(product_id))
    return {"deleted": True}

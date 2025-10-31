
    from sqlalchemy.orm import Session
    from sqlalchemy import or_, cast, String
    from app.models.model import Product, Company, Category
    from app.schemas.schemas import ProductCreate, ProductUpdate

    def search_products(db: Session, q: str, company_id: int | None, skip: int, limit: int):
        query = db.query(Product).join(Category, isouter=True).join(Company, isouter=True)

    
        query = query.filter(
            or_(
                Product.name.ilike(f"%{q}%"),
                Category.name.ilike(f"%{q}%"),
                cast(Product.price, String).ilike(f"%{q}%")
            )
        )

    
        if company_id:
            query = query.filter(Product.company_id == company_id)

    
        results = query.offset(skip).limit(limit).all()
        return results

    def get_products(db: Session):
        return db.query(Product).all()

    def get_product_by_id(db: Session, product_id: int):
        return db.query(Product).filter(Product.id == product_id).first()

    def create_product(db: Session, product: ProductCreate):
        product = get_product_by_id(db, product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product with id {product_id} not found."
            )
        new_product = Product(**product.dict())
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product

    def update_product(db: Session, product_id: int, updates: ProductUpdate):
        db_product = get_product_by_id(db, product_id)
        if not db_product:
            raise HTTPException(status_code=404, detail="Product not found")
        for field, value in updates.dict(exclude_unset=True).items():
            setattr(db_product, field, value)
        db.commit()
        db.refresh(db_product)
        return db_product

    def delete_product(db: Session, product_id: int):
        db_product = get_product_by_id(db, product_id)
        if db_product:
            db.delete(db_product)
            db.commit()
            return True
        return False

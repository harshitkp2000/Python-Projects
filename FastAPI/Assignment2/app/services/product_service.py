from prisma import Prisma
from app.db.db import db
from app.schemas.schemas import ProductCreate, ProductUpdate
from fastapi import HTTPException, status
from typing import Optional


async def get_products():
    return await db.product.find_many(include={"company": True, "category": True})


async def get_product_by_id(product_id: int):
    return await db.product.find_unique(where={"id": product_id})


async def create_product(product: ProductCreate):
    new_product = await db.product.create(data=product.dict())
    return new_product


async def update_product(product_id: int, updates: ProductUpdate):
    existing = await get_product_by_id(product_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    updated = await db.product.update(
        where={"id": product_id},
        data=updates.dict(exclude_unset=True)
    )
    return updated


async def delete_product(product_id: int):
    existing = await get_product_by_id(product_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    await db.product.delete(where={"id": product_id})
    return {"message": "Product deleted"}

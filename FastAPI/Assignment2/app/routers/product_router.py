from fastapi import APIRouter, Query, HTTPException
from typing import List, Optional
from app.schemas.schemas import ProductResponse, ProductCreate, ProductUpdate
from app.services import product_service

router = APIRouter(prefix="/products", tags=["Products"])



@router.get("/", response_model=List[ProductResponse])
async def get_all_products():
    return await product_service.get_products()

@router.post("/", response_model=ProductResponse)
async def create_product(product: ProductCreate):
    return await product_service.create_product(product)

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(product_id: int, updates: ProductUpdate):
    return await product_service.update_product(product_id, updates)

@router.delete("/{product_id}")
async def delete_product(product_id: int):
    return await product_service.delete_product(product_id)

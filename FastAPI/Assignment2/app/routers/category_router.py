from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.schemas import CategoryCreate, CategoryResponse
from app.services import category_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/", response_model=List[CategoryResponse])
async def get_all_categories():
    return await category_service.get_categories()

@router.post("/", response_model=CategoryResponse)
async def create_category(category: CategoryCreate):
    return await category_service.create_category(category)

@router.delete("/{category_id}")
async def delete_category(category_id: int):
    success = await category_service.delete_category(category_id)
    if not success:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted"}

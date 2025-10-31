from app.db.db import db
from app.schemas.schemas import CategoryCreate


async def get_categories():
    return await db.category.find_many()


async def get_category_by_id(category_id: int):
    return await db.category.find_unique(where={"id": category_id})

async def create_category(category: CategoryCreate):
    new_category = await db.category.create(data=category.model_dump())
    return new_category


async def delete_category(category_id: int):
    category = await db.category.find_unique(where={"id": category_id})
    if not category:
        return False
    await db.category.delete(where={"id": category_id})
    return True

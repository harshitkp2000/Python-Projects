from app.db.db import db
from app.schemas.schemas import CompanyCreate


async def get_companies():
    return await db.company.find_many()

async def get_company_by_id(company_id: int):
    return await db.company.find_unique(where={"id": company_id})


async def create_company(company: CompanyCreate):
    new_company = await db.company.create(data=company.model_dump())
    return new_company


async def delete_company(company_id: int):
    company = await db.company.find_unique(where={"id": company_id})
    if not company:
        return False
    await db.company.delete(where={"id": company_id})
    return True

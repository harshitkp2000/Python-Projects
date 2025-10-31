from fastapi import APIRouter, HTTPException
from typing import List
from app.schemas.schemas import CompanyCreate, CompanyResponse
from app.services import company_service

router = APIRouter(prefix="/companies", tags=["Companies"])


@router.get("/", response_model=List[CompanyResponse])
async def get_all_companies():
    return await company_service.get_companies()


@router.post("/", response_model=CompanyResponse)
async def create_company(company: CompanyCreate):
    return await company_service.create_company(company)


@router.delete("/{company_id}")
async def delete_company(company_id: int):
    success = await company_service.delete_company(company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Company not found")
    return {"message": "Company deleted"}

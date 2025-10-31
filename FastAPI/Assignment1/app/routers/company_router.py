
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.db import get_db
from app.schemas.schemas import CompanyCreate, CompanyResponse
from app.services import company_service

router = APIRouter(prefix="/companies", tags=["Companies"])

@router.get("/", response_model=list[CompanyResponse])
def get_all_companies(db: Session = Depends(get_db)):
    return company_service.get_companies(db)

@router.post("/", response_model=CompanyResponse)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    return company_service.create_company(db, company)

@router.delete("/{company_id}")
def delete_company(company_id: int, db: Session = Depends(get_db)):
    success = company_service.delete_company(db, company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Company not found")
    return {"message": "Company deleted"}

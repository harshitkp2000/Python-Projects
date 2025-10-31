
from sqlalchemy.orm import Session
from app.models.model import Company
from app.schemas.schemas import CompanyCreate

def get_companies(db: Session):
    return db.query(Company).all()

def get_company_by_id(db: Session, company_id: int):
    return db.query(Company).filter(Company.id == company_id).first()

def create_company(db: Session, company: CompanyCreate):
    new_company = Company(**company.dict())
    db.add(new_company)
    db.commit()
    db.refresh(new_company)
    return new_company

def delete_company(db: Session, company_id: int):
    db_company = get_company_by_id(db, company_id)
    if db_company:
        db.delete(db_company)
        db.commit()
        return True
    return False

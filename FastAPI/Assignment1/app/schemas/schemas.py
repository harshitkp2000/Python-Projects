from pydantic import BaseModel, Field
from typing import Optional, List



class CompanyBase(BaseModel):
    name: str = Field(..., example="OpenAI")
    location: Optional[str] = Field(None, example="San Francisco")


class CompanyCreate(CompanyBase):
    pass


class CompanyResponse(CompanyBase):
    id: int

    class Config:
        orm_mode = True  



class CategoryBase(BaseModel):
    name: str = Field(..., example="Electronics")


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int

    class Config:
        orm_mode = True




class ProductBase(BaseModel):
    name: str = Field(..., example="Laptop")
    price: int = Field(..., ge=0, example=999)


class ProductCreate(ProductBase):
    company_id: int = Field(..., example=1)
    category_id: Optional[int] = Field(None, example=1)


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[int] = None
    company_id: Optional[int] = None
    category_id: Optional[int] = None


class ProductResponse(ProductBase):
    id: int
    company_id: int
    category_id: Optional[int] = None

    class Config:
        orm_mode = True


class CompanyWithProducts(CompanyResponse):
  
    products: List[ProductResponse] = []


class CategoryWithProducts(CategoryResponse):
 
    products: List[ProductResponse] = []

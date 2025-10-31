

from fastapi import FastAPI
from app.db.db import Base, engine
from app.models import model
from app.routers import company_router, category_router, product_router


app = FastAPI(title="Product Management API", version="1.0.0")


Base.metadata.create_all(bind=engine)


app.include_router(company_router.router)
app.include_router(category_router.router)
app.include_router(product_router.router)

@app.get("/")
def home():
    return {"message": "Welcome to Product Management API"}

from fastapi import FastAPI
from app.db.db import db
from app.routers import product_router,company_router, category_router

app = FastAPI(title="Prisma Product API")

@app.on_event("startup")
async def startup():
    await db.connect()

@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()

app.include_router(product_router.router)
app.include_router(company_router.router)
app.include_router(category_router.router)

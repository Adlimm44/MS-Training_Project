from fastapi import FastAPI
from app.auth.db import engine, Base
from app.auth.routes import router as auth_router
from app.employee.routes import router as employee_router
from app.manager.routes import router as manager_router
from app.hr.routes import router as hr_router
from sqlalchemy import text

app = FastAPI(title="Leave Management System", version="1.0.0")

app.include_router(auth_router)
app.include_router(employee_router)
app.include_router(manager_router)
app.include_router(hr_router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def root():
    return {"message": "Leave Management System is running"}
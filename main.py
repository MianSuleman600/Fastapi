# app/main.py
from fastapi import FastAPI
from sqlmodel import SQLModel
from database import engine
from route import router  

app = FastAPI(title="Todo App")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

app.include_router(router)  

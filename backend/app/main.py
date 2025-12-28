from fastapi import FastAPI
from .db import create_db_and_tables
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(title="Job Tracker API", lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}


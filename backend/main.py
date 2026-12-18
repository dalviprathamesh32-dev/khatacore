from fastapi import FastAPI
from backend.routes import accounts
from backend.db import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/health")
def health_check():
    return {"message": "All okk and works fine"}

app.include_router(accounts.router)


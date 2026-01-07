from fastapi import FastAPI

from app.db.database import engine, Base
from app.routers.client import router as client_router
from app.routers.account import router as account_router

app = FastAPI(title="TokeniSaaS Core")

# Crear tablas
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(client_router)
app.include_router(account_router)


@app.get("/health")
def health():
    return {"status": "ok"}

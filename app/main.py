from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine, Base

# IMPORTANTE: importar models para registrar no metadata
from app.models import lutador  

app = FastAPI(title="Jiu-Jitsu API")

# Criar as tabelas automaticamente (apenas no dev)
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/db/ping")
def db_ping():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar_one()
    return {"db": "up", "result": int(result)}

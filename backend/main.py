
from fastapi import FastAPI

app = FastAPI(
    title="R.E Gold Intelligence",
    description="Gold Market Research Platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "R.E Gold Intelligence",
        "status": "running",
        "version": "0.1.0"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

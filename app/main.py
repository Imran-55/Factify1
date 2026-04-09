from fastapi import FastAPI
from app.routes.analyze import router as analyze_router

app = FastAPI(
    title="Financial Fake News Detection API",
    version="1.0"
)

app.include_router(analyze_router)

@app.get("/")
def home():
    return {"message": "API is running 🚀"}
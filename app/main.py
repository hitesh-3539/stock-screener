# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.endpoints import auth, screener  # Import the new screener endpoint

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Route groups
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["Authentication"])
app.include_router(screener.router, prefix=f"{settings.API_V1_STR}/screener", tags=["Stock Screener Engine"])

@app.get("/")
async def root_check():
    return {
        "status": "active",
        "runtime": "Python 3.14",
        "message": f"Welcome to the {settings.PROJECT_NAME} API backend layer."
    }
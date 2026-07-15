from fastapi import FastAPI
from api.routers import documents, query
from config.settings import settings
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.app_name,
    description="API for the Enterprise Regulatory Compliance & Document Audit System",
    version="0.1.0",
)

# Allow React frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(documents.router)
app.include_router(query.router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "app": settings.app_name}

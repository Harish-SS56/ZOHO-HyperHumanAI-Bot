from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from config import get_settings
from database import engine, Base
from router_webhook import router as webhook_router
from router_persona import router as persona_router
from router_drafts import router as drafts_router
from router_tasks import router as tasks_router
from app.api.router_workflows import router as workflows_router
from utils.logger import logger

settings = get_settings()

app = FastAPI(title="HyperHuman AI Backend", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(webhook_router)
app.include_router(persona_router)
app.include_router(drafts_router)
app.include_router(tasks_router)
app.include_router(workflows_router)

@app.on_event("startup")
async def startup():
    logger.info("Starting HyperHuman AI Backend...")
    # Create tables if they don't exist (for dev simplicity)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("Database tables created (if not existed).")

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global Exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "detail": str(exc) if settings.ENV == "dev" else "An unexpected error occurred."}
    )

@app.get("/health")
async def health_check():
    return {"status": "ok", "version": "1.0.0"}

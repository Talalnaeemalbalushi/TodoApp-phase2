from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response

from app.config import settings
from app.database import create_tables
from app.routes.tasks import router as tasks_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup."""
    create_tables()
    yield


app = FastAPI(
    title="Todo Application REST API - Phase II",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks_router)


@app.get("/", tags=["Health"])
def root():
    """Health check / welcome endpoint."""
    return {"status": "ok", "message": "Todo API is running", "version": "1.0.0"}


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    """Suppress browser favicon requests."""
    return Response(status_code=204)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Return 500 without leaking internal details (FR-014)."""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )

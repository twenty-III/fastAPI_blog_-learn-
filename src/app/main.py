from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .adapters.in_memory_repository import InMemoryPostRepository
from .domain.services import PostService
from .entrypoints.api_routes import router as api_router
from .entrypoints.exception_handlers import register_exception_handlers
from .entrypoints.web_routes import router as web_router

app = FastAPI()

# --- Wire up the hexagonal layers ---
repository = InMemoryPostRepository()
service = PostService(repository)
app.state.post_service = service

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include routers (web pages + JSON API)
app.include_router(web_router)
app.include_router(api_router)

# Register custom exception handlers
register_exception_handlers(app)

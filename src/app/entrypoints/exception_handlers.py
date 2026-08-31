from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.domain.services import PostNotFoundError

templates = Jinja2Templates(directory="templates")


def general_exception_handler(request: Request, exc: StarletteHTTPException):
    """Handle generic HTTP exceptions for both API and HTML routes."""
    message = (
        exc.detail
        if exc.detail
        else "an error occurred, please check your request and try again"
    )
    if request.url.path.startswith("/api"):
        return JSONResponse(status_code=exc.status_code, content={"detail": message})
    return templates.TemplateResponse(
        request=request,
        name="error.jinja",
        status_code=exc.status_code,
        context={
            "title": exc.status_code,
            "status_code": exc.status_code,
            "message": message,
        },
    )


def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle request validation errors differently for API and HTML routes."""
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": exc.errors()},
        )
    return templates.TemplateResponse(
        request=request,
        name="error.jinja",
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        context={
            "title": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "status_code": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "message": "invalid request, please check your input and try again",
        },
    )


def post_not_found_handler(request: Request, exc: PostNotFoundError):
    """Convert domain PostNotFoundError into proper HTTP 404 responses."""
    message = str(exc)
    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": message},
        )
    return templates.TemplateResponse(
        request=request,
        name="error.jinja",
        status_code=status.HTTP_404_NOT_FOUND,
        context={
            "title": status.HTTP_404_NOT_FOUND,
            "status_code": status.HTTP_404_NOT_FOUND,
            "message": message,
        },
    )


def register_exception_handlers(app: FastAPI):
    """Register all exception handlers with a FastAPI app instance."""
    app.exception_handler(StarletteHTTPException)(general_exception_handler)
    app.exception_handler(RequestValidationError)(validation_exception_handler)
    app.exception_handler(PostNotFoundError)(post_not_found_handler)

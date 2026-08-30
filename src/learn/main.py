from typing import Any

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarlleteHTTPException

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

posts: list[dict[str, Any]] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]


@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.jinja",
        context={
            "title": "home",
            "posts": posts,
        },
    )


@app.get("/post/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            title = post["title"][:50]
            return templates.TemplateResponse(
                request=request,
                name="post.jinja",
                context={
                    "title": title,
                    "post": post,
                },
            )

    return templates.TemplateResponse(
        request=request,
        name="error.jinja",
        context={
            "status_code": status.HTTP_404_NOT_FOUND,
            "message": "post not found",
        },
    )


@app.get("/api/posts")
def get_posts():
    return posts


@app.get("/api/posts/{post_id}")
def get_post(post_id: int):
    for post in posts:
        if post.get("id") == post_id:
            return post

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")


@app.exception_handler(StarlleteHTTPException)
def general_exception_handler(request: Request, exception: StarlleteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "an error occured, please check your request and try again"
    )

    if request.url.path.startswith("/api"):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )

    return templates.TemplateResponse(
        request=request,
        name="error.jinja",
        status_code=exception.status_code,
        context={
            "title": exception.status_code,
            "status_code": exception.status_code,
            "message": message,
        },
    )

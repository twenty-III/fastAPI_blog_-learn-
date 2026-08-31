from dataclasses import asdict

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from . import PostServiceDep

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/", include_in_schema=False, name="home")
@router.get("/posts", include_in_schema=False, name="posts")
async def home_page(request: Request, service: PostServiceDep):
    posts = service.get_all_posts()
    return templates.TemplateResponse(
        request=request,
        name="home.jinja",
        context={
            "title": "home",
            "posts": [asdict(p) for p in posts],
        },
    )


@router.get("/posts/{post_id}", include_in_schema=False)
async def post_page(request: Request, post_id: int, service: PostServiceDep):
    post = service.get_post_by_id(post_id)
    title = post.title[:50]
    return templates.TemplateResponse(
        request=request,
        name="post.jinja",
        context={"title": title, "post": asdict(post)},
    )

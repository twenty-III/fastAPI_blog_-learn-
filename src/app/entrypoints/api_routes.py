from dataclasses import asdict

from fastapi import APIRouter

from . import PostServiceDep
from .schemas import PostResponse

router = APIRouter(prefix="/api")


@router.get("/posts", response_model=list[PostResponse])
async def get_posts(service: PostServiceDep):
    posts = service.get_all_posts()
    return [PostResponse(**asdict(p)) for p in posts]


@router.get("/posts/{post_id}", response_model=PostResponse)
async def get_post(post_id: int, service: PostServiceDep):
    post = service.get_post_by_id(post_id)
    return PostResponse(**asdict(post))

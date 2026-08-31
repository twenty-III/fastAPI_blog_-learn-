# entrypoints package — how the outside world calls into the application

from typing import Annotated

from fastapi import Depends, Request

from app.domain.services import PostService


def _get_post_service(request: Request) -> PostService:
    return request.app.state.post_service


PostServiceDep = Annotated[PostService, Depends(_get_post_service)]

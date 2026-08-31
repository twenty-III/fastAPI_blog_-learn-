from .models import Post
from .ports import PostRepository


class PostNotFoundError(Exception):
    """Raised when a requested post does not exist."""

    def __init__(self, post_id: int) -> None:
        self.post_id = post_id
        super().__init__(f"Post with id {post_id} not found")


class PostService:
    """Application service encapsulating post-related business logic."""

    def __init__(self, repository: PostRepository) -> None:
        self._repository = repository

    def get_all_posts(self) -> list[Post]:
        return self._repository.list_all()

    def get_post_by_id(self, post_id: int) -> Post:
        post = self._repository.get_by_id(post_id)
        if post is None:
            raise PostNotFoundError(post_id)
        return post

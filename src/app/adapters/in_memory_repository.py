from app.domain.models import Post


class InMemoryPostRepository:
    """Adapter that stores posts in memory.

    Implements the PostRepository port. Swap this out for a database-backed
    repository without touching the domain or entrypoints.
    """

    def __init__(self) -> None:
        self._posts: list[Post] = [
            Post(
                id=1,
                author="Corey Schafer",
                title="FastAPI is Awesome",
                content="This framework is really easy to use and super fast.",
                date_posted="April 20, 2025",
            ),
            Post(
                id=2,
                author="Jane Doe",
                title="Python is Great for Web Development",
                content="Python is a great language for web development, and FastAPI makes it even better.",
                date_posted="April 21, 2025",
            ),
        ]

    def list_all(self) -> list[Post]:
        return list(self._posts)

    def get_by_id(self, post_id: int) -> Post | None:
        for post in self._posts:
            if post.id == post_id:
                return post
        return None

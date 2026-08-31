from typing import Protocol

from .models import Post


class PostRepository(Protocol):
    """Port defining how the domain accesses post storage.

    Any adapter (in-memory, SQL, Mongo, etc.) must implement this interface.
    """

    def list_all(self) -> list[Post]: ...

    def get_by_id(self, post_id: int) -> Post | None: ...

from dataclasses import dataclass


@dataclass(frozen=True)
class Post:
    """Domain entity representing a blog post."""

    id: int
    author: str
    title: str
    content: str
    date_posted: str

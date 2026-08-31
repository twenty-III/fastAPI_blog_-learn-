from pydantic import BaseModel


class PostResponse(BaseModel):
    """API response schema for a blog post."""

    id: int
    author: str
    title: str
    content: str
    date_posted: str

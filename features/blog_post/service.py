from typing import List, Optional, Dict, Any
from db.repositories.blog_post_repository import BlogPostRepository
from db.models.blog_post import BlogPost


class BlogPostService:
    def __init__(self):
        self.repo = BlogPostRepository()

    def get_all(self, limit: int = 100) -> List[BlogPost]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[BlogPost]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[BlogPost]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[BlogPost]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[BlogPost]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

from typing import List, Optional, Dict, Any
from db.repositories.testimonial_repository import TestimonialRepository
from db.models.testimonial import Testimonial


class TestimonialService:
    def __init__(self):
        self.repo = TestimonialRepository()

    def get_all(self, limit: int = 100) -> List[Testimonial]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[Testimonial]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[Testimonial]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[Testimonial]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[Testimonial]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

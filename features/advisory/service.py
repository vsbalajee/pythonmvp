from typing import List, Optional, Dict, Any
from db.repositories.advisory_repository import AdvisoryRepository
from db.models.advisory import Advisory


class AdvisoryService:
    def __init__(self):
        self.repo = AdvisoryRepository()

    def get_all(self, limit: int = 100) -> List[Advisory]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[Advisory]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[Advisory]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[Advisory]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[Advisory]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

from typing import List, Optional, Dict, Any
from db.repositories.service_repository import ServiceRepository
from db.models.service import Service


class ServiceService:
    def __init__(self):
        self.repo = ServiceRepository()

    def get_all(self, limit: int = 100) -> List[Service]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[Service]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[Service]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[Service]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[Service]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

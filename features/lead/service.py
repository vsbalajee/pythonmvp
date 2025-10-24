from typing import List, Optional, Dict, Any
from db.repositories.lead_repository import LeadRepository
from db.models.lead import Lead


class LeadService:
    def __init__(self):
        self.repo = LeadRepository()

    def get_all(self, limit: int = 100) -> List[Lead]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[Lead]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[Lead]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[Lead]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[Lead]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

from typing import List, Optional, Dict, Any
from db.repositories.subscriber_repository import SubscriberRepository
from db.models.subscriber import Subscriber


class SubscriberService:
    def __init__(self):
        self.repo = SubscriberRepository()

    def get_all(self, limit: int = 100) -> List[Subscriber]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[Subscriber]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[Subscriber]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[Subscriber]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[Subscriber]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

from typing import List, Optional, Dict, Any
from db.repositories.case_study_repository import CaseStudyRepository
from db.models.case_study import CaseStudy


class CaseStudyService:
    def __init__(self):
        self.repo = CaseStudyRepository()

    def get_all(self, limit: int = 100) -> List[CaseStudy]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[CaseStudy]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[CaseStudy]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[CaseStudy]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[CaseStudy]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

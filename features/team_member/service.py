from typing import List, Optional, Dict, Any
from db.repositories.team_member_repository import TeamMemberRepository
from db.models.team_member import TeamMember


class TeamMemberService:
    def __init__(self):
        self.repo = TeamMemberRepository()

    def get_all(self, limit: int = 100) -> List[TeamMember]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[TeamMember]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[TeamMember]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[TeamMember]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[TeamMember]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

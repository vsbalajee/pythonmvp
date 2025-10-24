from typing import List, Optional, Dict, Any
from db.repositories.asset_download_repository import AssetDownloadRepository
from db.models.asset_download import AssetDownload


class AssetDownloadService:
    def __init__(self):
        self.repo = AssetDownloadRepository()

    def get_all(self, limit: int = 100) -> List[AssetDownload]:
        return self.repo.list(limit=limit)

    def get_by_id(self, id: str) -> Optional[AssetDownload]:
        return self.repo.get(id)

    def create(self, data: Dict[str, Any]) -> Optional[AssetDownload]:
        return self.repo.create(data)

    def update(self, id: str, data: Dict[str, Any]) -> Optional[AssetDownload]:
        return self.repo.update(id, data)

    def delete(self, id: str) -> bool:
        return self.repo.delete(id)

    def search(self, query: str) -> List[AssetDownload]:
        items = self.get_all()
        return [item for item in items if query.lower() in str(item).lower()]

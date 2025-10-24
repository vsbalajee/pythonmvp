from typing import List, Optional, Dict, Any
from db.engine import get_db
from db.models.asset_download import AssetDownload


class AssetDownloadRepository:
    def __init__(self):
        self.db = get_db()
        self.table = "asset_download"

    def list(self, limit: int = 100, offset: int = 0) -> List[AssetDownload]:
        client = self.db.get_client()
        if not client:
            return []

        response = client.table(self.table).select("*").eq("is_deleted", False).range(offset, offset + limit - 1).execute()
        return [self._to_model(row) for row in response.data]

    def get(self, id: str) -> Optional[AssetDownload]:
        client = self.db.get_client()
        if not client:
            return None

        response = client.table(self.table).select("*").eq("id", id).eq("is_deleted", False).maybeSingle().execute()
        return self._to_model(response.data) if response.data else None

    def create(self, data: Dict[str, Any]) -> Optional[AssetDownload]:
        client = self.db.get_client()
        if not client:
            return None

        response = client.table(self.table).insert(data).execute()
        return self._to_model(response.data[0]) if response.data else None

    def update(self, id: str, data: Dict[str, Any]) -> Optional[AssetDownload]:
        client = self.db.get_client()
        if not client:
            return None

        response = client.table(self.table).update(data).eq("id", id).execute()
        return self._to_model(response.data[0]) if response.data else None

    def delete(self, id: str) -> bool:
        client = self.db.get_client()
        if not client:
            return False

        client.table(self.table).update({"is_deleted": True}).eq("id", id).execute()
        return True

    def _to_model(self, data: Dict[str, Any]) -> AssetDownload:
        return AssetDownload(**data)

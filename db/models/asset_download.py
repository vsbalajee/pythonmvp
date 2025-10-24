from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class AssetDownload:
    id: Optional[str] = None
    title: Optional[str] = None
    asset_type: Optional[str] = None
    file_url: Optional[str] = None
    requires_email: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

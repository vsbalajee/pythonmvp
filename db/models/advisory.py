from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Advisory:
    id: Optional[str] = None
    title: Optional[str] = None
    severity: Optional[str] = None
    cve: Optional[str] = None
    content: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

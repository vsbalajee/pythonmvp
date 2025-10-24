from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class CaseStudy:
    id: Optional[str] = None
    title: Optional[str] = None
    client_name: Optional[str] = None
    industry: Optional[str] = None
    summary: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

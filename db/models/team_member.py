from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class TeamMember:
    id: Optional[str] = None
    name: Optional[str] = None
    designation: Optional[str] = None
    bio: Optional[str] = None
    photo_url: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

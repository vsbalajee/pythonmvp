from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Subscriber:
    id: Optional[str] = None
    email: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Testimonial:
    id: Optional[str] = None
    client_name: Optional[str] = None
    quote: Optional[str] = None
    rating: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_deleted: bool = False

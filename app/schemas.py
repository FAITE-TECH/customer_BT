from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EventIn(BaseModel):
    timestamp: Optional[datetime]
    visitorid: str
    event: str
    itemid: str
    transactionid: Optional[str]

class EventOut(EventIn):
    id: int

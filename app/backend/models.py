from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str

class User(BaseModel):
    id: str
    name: str
    online: bool
    last_seen: Optional[str]
    created_at: str

class Activity(BaseModel):
    action: str
    timestamp: str

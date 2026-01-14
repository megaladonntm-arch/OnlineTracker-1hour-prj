from fastapi import APIRouter, HTTPException
from app.backend.models import UserCreate, User
from app.backend.database import (
    get_all_users, add_user, log_activity, 
    get_user_status, get_user_history
)

router = APIRouter(prefix="/api", tags=["users"])

@router.get("/users")
async def get_users():
    users_data = get_all_users()
    result = {}
    for user_id, name, created_at in users_data:
        is_online, last_seen = get_user_status(user_id)
        result[user_id] = {
            "id": user_id,
            "name": name,
            "online": is_online,
            "last_seen": last_seen,
            "created_at": created_at
        }
    return result

@router.post("/user")
async def create_user(user: UserCreate):
    user_id = add_user(user.name)
    return {"id": user_id, "name": user.name}

@router.post("/user/{user_id}/ping")
async def ping_user(user_id: str):
    users_data = get_all_users()
    user_exists = any(u[0] == user_id for u in users_data)
    if not user_exists:
        raise HTTPException(status_code=404, detail="User not found")
    log_activity(user_id, "active")
    return {"status": "ok"}

@router.get("/user/{user_id}/history")
async def get_history(user_id: str):
    users_data = get_all_users()
    user_exists = any(u[0] == user_id for u in users_data)
    if not user_exists:
        raise HTTPException(status_code=404, detail="User not found")
    history = get_user_history(user_id)
    return [{"action": h[0], "timestamp": h[1]} for h in history]

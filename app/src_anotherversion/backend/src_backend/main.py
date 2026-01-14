from fastapi import FastAPI
from src_backend.models import User, Track

app: str = FastAPI()
isOnline: bool = True
@app.get("/")
def read_root():
    return {"message": "Program just see that people is online or not"}

@app.post("/track_user/{user_id}")

#online tracker system goes here
#i will do it later
#all online tracker systems go here
def track_user_online_status(user_id: int) -> bool:
    # Placeholder function to track if a user is online
    # In a real implementation, this would check a database or in-memory store
    return isOnline
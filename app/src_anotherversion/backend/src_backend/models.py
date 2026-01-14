from pydantic import BaseModel
from typing import List
from fastapi import *

class User(BaseModel):
    id: int
    name: str
    surname: str
    age: int

#i will do it later

#all reg systems go here
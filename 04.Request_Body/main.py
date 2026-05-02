from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class User(BaseModel):
    name:str
    adderss:Optional[str]=None
    Age:float
    GAP:float | None=None

@app.post("/user")
async def create_user(user:User):
    return user
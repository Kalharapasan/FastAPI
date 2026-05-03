from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/user")
async def read_user(q:str |None =None):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if q:
        result.update({"q":q})
    return result
    
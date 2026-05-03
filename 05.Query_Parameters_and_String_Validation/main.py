from fastapi import FastAPI,Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/user")
async def read_user(massge:str |None =None):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/userii")
async def read_userII(massge:str |None =Query(None,max_length=10)):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/useriii")
async def read_userIII(massge:str |None =Query(None,max_length=10,regex="Hello")):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/useriv")
async def read_userIV(massge:str |None =Query("Hello",min_length=3,max_length=10)):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/userv")
async def read_userV(massge:str=Query(...,min_length=3,max_length=10)):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if massge:
        result.update({"massge":massge})
    return result
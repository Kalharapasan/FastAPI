from fastapi import FastAPI,Query
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/user")
async def read_user(massge:str |None =None):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/userii")
async def read_userII(massge:str |None =Query(None,max_length=10)):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/useriii")
async def read_userIII(massge:str |None =Query(None,max_length=10,regex="Hello")):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/useriv")
async def read_userIV(massge:str |None =Query("Hello",min_length=3,max_length=10)):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/userv")
async def read_userV(massge:str=Query(...,min_length=3,max_length=10)):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result

@app.get("/uservi")
async def read_userVI(massge:list[str]=Query(["Hello","Can I help You"])):
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result


@app.get("/uservii")
async def read_userVII(massge:str |None =Query(
    None,
    min_length=3,
    max_length=10,
    title="This is User Massege",
    description="Enter You Massege",
    deprecated=True,
    alias='user-masseage')
                       ):
    
    result = {"user":[{"user_name":"Pasan"},{"user_age":20}]}
    if massge:
        result.update({"massge":massge})
    return result

@app.get("/user/hidden")
async def hidden_qurey_route(hidden_query : str | None =Query(None,include_in_schema=False)):
    if hidden_query:
        return{"hidden_query":hidden_query}
    return {"hidden_query":"Not found"}
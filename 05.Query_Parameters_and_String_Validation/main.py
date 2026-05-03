from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class User(BaseModel):
    fname:str | None=None
    lname:str | None=None
    adderss:Optional[str]=None
    Age:float
    
@app.post("/user")
async def create_user(user:User):
    return user

@app.post("/userII")
async def create_userII(user:User) :
    user_dct = user.dict()
    if user.fname:
        fullname = user.fname +" "+ user.lname
        user_dct.update({"full_name":fullname})
    return user_dct

@app.put("/userII/{user_id}")
async def create_user_with_put(user_id:int,user:User,q:str | None = None):
    result = {"user_id":user_id,**user.dict()}
    if q:
        result.update({"q":q})
    return result

@app.get("/user")
async def read_user(q:str |None =None):
    result = {"user":[{"user_job":"Software Engineer"},{"salary":500000.00}]}
    if q:
        result.update({"q":q})
    return result
    
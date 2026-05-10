from fastapi import FastAPI,Query,Path
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

@app.get("/user_validation/{user_id}")
async def read_user_validation(user_id:int = Path(...,title = "The ID of the User to get"),q:str |None =Query(None,alias='user-query')):
    result= {"user_id":user_id}
    if q:
        result.update({"q":q})
    return result

@app.get("/user_validationII/{user_id}")
async def read_user_validationII(*,user_id:int = Path(...,title = "The ID of the User to get",ge=10),q:str ):
    result= {"user_id":user_id}
    if q:
        result.update({"q":q})
    return result

@app.get("/user_validationIII/{user_id}")
async def read_user_validationIII(*,user_id:int = Path(...,title = "The ID of the User to get",ge=10),q:str ="Hello" ):
    result= {"user_id":user_id}
    if q:
        result.update({"q":q})
    return result

@app.get("/user_validationIV/{user_id}")
async def read_user_validationIV(*,user_id:int = Path(...,title = "The ID of the User to get",ge=10,le=100),q:str ="Hello" ):
    result= {"user_id":user_id}
    if q:
        result.update({"q":q})
    return result


@app.get("/user_validationV/{user_id}")
async def read_user_validationV(*,user_id:int = Path(...,title = "The ID of the User to get",ge=10,le=100),q:str ="Hello" ,size :float  =Query(...,gt=0,le=7.75)):
    result= {"user_id":user_id,"size":size}
    if q:
        result.update({"q":q})
    return result


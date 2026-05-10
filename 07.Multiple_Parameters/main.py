from fastapi import FastAPI, Query, Path,Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class User(BaseModel):
    fname: str | None = None
    lname: str | None = None
    age: int
    address: str

class Item(BaseModel):
    item_name: str
    price: float | None = None

@app.put("/user/{user_id}")
async def update_user(
    *,
    user_id: int = Path(..., title="The Id of the user to get", ge=0, le=150),
    q: str | None = None,
    user: User | None = None
):
    
    result = {"user_id": user_id}
    if q:
        result.update({"q": q})
    if user:
        result.update({"user": user})
    
    return result


@app.put("/userII/{user_id}")
async def update_userII(
    *,
    user_id: int = Path(..., title="The Id of the user to get", ge=0, le=150),
    q: str | None = None,
    user: User | None = None,
    item: Item | None = None
):
    
    result = {"user_id": user_id}
    if q:
        result.update({"q": q})
    if user:
        result.update({"user": user})
    
    if item:
        result.update({"item": item})
    
    return result


@app.put("/userIII/{user_id}")
async def update_userIII(
    *,
    user_id: int = Path(..., title="The Id of the user to get", ge=0, le=150),
    q: str | None = None,
    user: User | None = None,
    item: Item | None = None,
    importance : int
    
):
    
    result = {"user_id": user_id}
    if q:
        result.update({"q": q})
    if user:
        result.update({"user": user})
    
    if item:
        result.update({"item": item})
    
    if importance:
        result.update({"importance": importance})
    
    return result


@app.put("/userIV/{user_id}")
async def update_userIV(
    *,
    user_id: int = Path(..., title="The Id of the user to get", ge=0, le=150),
    q: str | None = None,
    user: User | None = None,
    item: Item | None = None,
    importance : int = Body(...)
    
):
    
    result = {"user_id": user_id}
    if q:
        result.update({"q": q})
    if user:
        result.update({"user": user})
    
    if item:
        result.update({"item": item})
    
    if importance:
        result.update({"importance": importance})
    
    return result


@app.put("/userV/{user_id}")
async def update_userV(
    *,
    user_id: int = Path(..., title="The Id of the user to get", ge=0, le=150),
    q: str | None = None,
    user: User | None = None,
    item: Item = Body(...,embed=True)
):
    result = {"user_id": user_id}
    if q:
        result.update({"q": q})
    if user:
        result.update({"user": user})
    
    if item:
        result.update({"item": item})
    
    return result
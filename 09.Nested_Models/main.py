from enum import Enum
from fastapi import FastAPI, Query, Path,Body
from pydantic import BaseModel, Field,HttpUrl
from typing import Optional

app = FastAPI()

class Image(BaseModel):
    url:HttpUrl
    name:str

class Item(BaseModel):
    name:str
    description: str |None =None
    price:float 
    tax:float |None =None
    tag:set[str] =set()
    image:list[Image] | None =None

class Offer(BaseModel):
    name:str
    description:str |None =None
    price:float
    item:list[Item]

@app.put("/item/{item_id}")
async def update_item(item_id:int,item:Item):
    results = {"item_id":item_id,"item":item}
    return results

@app.post("/offers")
async def create_offer(offer:Offer):
    return offer

@app.post("images/multipleI")
async def create_multiple_imagesI(images:list[Image]):
    return images

@app.post("images/multipleII")
async def create_multiple_imagesII(images:list[Image] = Body(...,embed=True)):
    return images

@app.post("/blah")
async def create_some_blahs(blahs:dict[int,float]):
    return blahs
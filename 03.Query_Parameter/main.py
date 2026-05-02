from fastapi import FastAPI
from typing import Optional

app = FastAPI()


item_db = [{"item_name":"HP Laptop"},{"item_name":"ASUSA Laptop"},{"item_name":"Dell Laptop"},{"item_name":"iPhone"},{"item_name":"Samsong Phone"},{"item_name":"Nokia Phone"},{"item_name":"Fixel Phone"},{"item_name":"Watter Bottel"},{"item_name":"Book"},{"item_name":"Ipda"},{"item_name":"Red Pen"},{"item_name":"Black Pen"}]

@app.get("/item")
async def list_item(skip : int =0,limit: int =3):
    return item_db[skip:skip+limit]

@app.get("/item/{item_id}")
async def get_item_optional(item_id:str , q:str| None = None):
    if q:
        return {"item_id":item_id,"q":q}
    return {"item_id":item_id}

@app.get("/items/{item_id}")
async def get_item_optional2(item_id:str , q:str| None = None ,short:bool =False):
    item = {"item_id":item_id}
    if q:
        item.update({"q":q})
    if not short : 
        item.update({
            "description":"Hello how are you my friend"
        })
    return item

@app.get("/user/{user_id}/item/{user_name}")
async def get_user_item(user_id:int,user_name :str,q:str |None = None ,short:bool=False):
    item = {"user_name":user_name,"owner_id":user_id}
    if q:
        item.update({"q":q})
    if not short : 
        item.update({
            "description":"Hello how are you my friend"
        })
    return item
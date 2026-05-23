from fastapi import FastAPI, Query, Path,Body
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class Item (BaseModel):
    name :str
    description: str |None = Field(None,title="The description of the item",max_length =3000)
    price:float =Field(...,gt=0,description="The price must be greater than zero.")
    tax:float |None =None

@app.put("/item/{item_id}")
async def update_item(item_id:int,item:Item =Body(...,embed=True)):
    results = {"item_id":item_id,"item":item}
    return results
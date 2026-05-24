from fastapi import FastAPI, Query, Path,Body
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class ItemI(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

    class Config:
        schema_extra = {
            "example": {
                "name": "Foo",
                "description": "A very nice Item",
                "price": 10.90,
                "tax": 1.87
            }
        }


@app.put("/itemI/{item_id}")
async def update_itemI(item_id: int, item: ItemI):
    results = {"item_id": item_id,"item": item}
    return results



class ItemII(BaseModel):
    name: str = Field(..., example="Foo")
    description: str | None = Field(None,example="A very nice Item")
    price: float = Field(...,example=10.90)
    tax: Optional[float] = Field(None,example=1.87)


@app.put("/itemII/{item_id}")
async def update_itemII(item_id: int, itemII: ItemII):
    results = {"item_id": item_id,"item": itemII}
    return results

class ItemIII(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.put("/itemIII/{item_id}")
async def update_itemIII(item_id: int, itemIII: ItemIII =Body(
    ...,
    example= {
                "name": "Foo",
                "description": "A very nice Item",
                "price": 10.90,
                "tax": 1.87
            }
    
)):
    results = {"item_id": item_id,"item": itemIII}
    return results


class ItemIV(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.put("/itemsIV/{item_id}")
async def update_itemIV(
    item_id: int,
    itemIV: ItemIV = Body(
        ...,
        openapi_examples={
            "normal": {
                "summary": "A normal example",
                "description": "A __normal__ item works _correctly_.",
                "value": {
                    "name": "Foo",
                    "description": "A very nice Item",
                    "price": 16.25,
                    "tax": 1.67,
                }
            },
            "converted": {
                "summary": "An example with converted data",
                "description": "FastAPI can convert price `strings` to actual number",
                "value": {
                    "name": "Bar", 
                    "price": "16.25"
                },
            },
            "invalid": {
                "summary": "Invalid data is rejected with an error",
                "description": "An example that will fail validation",
                "value": {
                    "name": "Baz", 
                    "price": "sixteen point two five..."
                },
            },
        },
    ),
):
    results = {"item_id": item_id, "item": itemIV}
    return results
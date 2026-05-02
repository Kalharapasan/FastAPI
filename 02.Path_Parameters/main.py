from fastapi import FastAPI
from enum import Enum

app = FastAPI()


@app.get("/item")
async def list_item():
    return {"Message":"List Item Route"}

@app.get("/item/{item_id}")
async def get_item(item_id):
    return {"Item_ID":item_id}

@app.get("/userAge/{age}")
async def get_item(age:int):
    return {"User_Age":age}

@app.get("/userName/{name}")
async def get_item(name:str):
    return {"User_name":name}


@app.get("/users/{user_id}")
async def get_user(user_id:str):
    return {"user_id":user_id}

@app.get("/user/me")
async def get_current_user():
     return {"message":"This is current user"}

class FoodEnum(str,Enum):
    fruits ="furits"
    vegetables = "vegetables"
    dairy = "dairy"

@app.get("/foods/{food_name}")
async def get_food(food_name:FoodEnum):
    if food_name == FoodEnum.vegetables:
        return {"food_name":food_name,"message":"you are helthy"}
    
    if food_name.value == "furits":
        return {"food_name":food_name,"message":"you are helthy,but like sweet things"}
    
    return {"food_name":food_name,"message":"i like chocolate milk"}
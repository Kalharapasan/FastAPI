from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"Message": "hello from the post route"}


@app.post("/")
async def post():
    return {"Message": "Hello World"}


@app.put("/")
async def put():
    return {"Message":"hello from the put method"}


# @app.get("/",description="This is our first route.",deprecated=True)
# async def base_get_route():
#     return {"Message": "hello from the post route"}
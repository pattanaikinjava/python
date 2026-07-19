from contextlib import nullcontext

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/name/{parameter}")
def get_name(parameter: int):
   name = None

   if parameter == 1:
       name = "Debasnana Pattanaik!"

   return {
        "name": f"Hello, {name}"
    }


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
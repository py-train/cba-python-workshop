"""
FastAPI hello world — warm up before implementing api.py in the Incident Analyzer.

FastAPI auto-generates interactive docs at /docs. To run:
    uvicorn fastapi_hello:app --reload
Then open http://localhost:8000/docs
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Hello API")


class Item(BaseModel):
    # TODO: add fields: name (str), quantity (int), price (float)
    pass


# TODO: implement GET / that returns {"message": "Hello, workshop!"}
# Hint: @app.get("/")  def root(): ...


# TODO: implement POST /items that:
#   - accepts an Item body
#   - returns the item back with an extra field "total" = quantity * price
# Hint: @app.post("/items")  def create_item(item: Item): ...


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
    # Visit http://localhost:8000/docs to explore your API interactively

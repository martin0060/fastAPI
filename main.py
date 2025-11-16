from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict



app = FastAPI(
    title="My REST API",
    description="A simple CRUD API built with FastAPI.",
    version="1.0.0",
)

# -------------------------------
# Data Model
# -------------------------------
class Item(BaseModel):
    name: str = Field(..., example="iPhone 16")
    price: float = Field(..., example=999)
    in_stock: bool = Field(True, example=True)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "MacBook Pro",
                "price": 2499,
                "in_stock": True
            }
        }


# -------------------------------
# Fake Database (In-memory)
# -------------------------------
items: Dict[int, Item] = {}
items_db = {}
next_id = 1


# -------------------------------
# CRUD Operations
# -------------------------------

# CREATE
@app.post("/items", tags=["Items"], summary="Create an item", status_code=201)
def create_item(item: Item):
    """
    Create a new item and return its ID
    """
    item_id = len(items)+1
    items[item_id] = item
    return {"id": item_id, "item":item}


@app.get("/items/{item_id}", tags=["Items"], summary="Get an item")
def read_item(item_id: int):
    """
    Retrieve a single item by ID.
    """
    return items.get(item_id)


@app.put("/items/{item_id}", tags=["Items"], summary="Update an item")
def update_item(item_id: int, item: Item):
    """
    Update an existing item by ID.
    """
    items[item_id] = item
    return {"id": item_id, "item": item}


@app.delete("/items/{item_id}", tags=["Items"], summary="Delete an item")
def delete_item(item_id: int):
    """
    Delete an item from the database.
    """
    if item_id in items:
        del items[item_id]
    return {"message": "Item deleted"}
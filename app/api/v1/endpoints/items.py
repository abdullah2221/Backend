from __future__ import annotations

from typing import List

from fastapi import APIRouter, HTTPException, status

from app.models.item import Item, ItemCreate, ItemUpdate
import app.services.item_service as svc

router = APIRouter()


@router.get("", response_model=List[Item], summary="List all items")
async def list_items():
    """Retrieve all items."""
    return svc.get_all_items()


@router.get("/{item_id}", response_model=Item, summary="Get item by ID")
async def get_item(item_id: int):
    """Retrieve a single item by its ID."""
    item = svc.get_item(item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED, summary="Create item")
async def create_item(data: ItemCreate):
    """Create a new item."""
    return svc.create_item(data)


@router.put("/{item_id}", response_model=Item, summary="Update item")
async def update_item(item_id: int, data: ItemUpdate):
    """Update an existing item by ID."""
    item = svc.update_item(item_id, data)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete item")
async def delete_item(item_id: int):
    """Delete an item by ID."""
    if not svc.delete_item(item_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")

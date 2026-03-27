from __future__ import annotations

from typing import Dict, List, Optional
from app.models.item import Item, ItemCreate, ItemUpdate


# In-memory store for demonstration (replace with DB in production)
_store: Dict[int, Item] = {}
_counter: int = 0


def get_all_items() -> List[Item]:
    return list(_store.values())


def get_item(item_id: int) -> Optional[Item]:
    return _store.get(item_id)


def create_item(data: ItemCreate) -> Item:
    global _counter
    _counter += 1
    item = Item(id=_counter, **data.model_dump())
    _store[_counter] = item
    return item


def update_item(item_id: int, data: ItemUpdate) -> Optional[Item]:
    item = _store.get(item_id)
    if not item:
        return None
    updated = item.model_copy(update=data.model_dump(exclude_unset=True))
    _store[item_id] = updated
    return updated


def delete_item(item_id: int) -> bool:
    if item_id in _store:
        del _store[item_id]
        return True
    return False

from __future__ import annotations

import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app


@pytest.mark.asyncio
async def test_list_items_empty():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/items")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_create_and_get_item():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create
        payload = {"title": "Test Item", "description": "A test item", "price": 9.99}
        create_resp = await client.post("/api/v1/items", json=payload)
        assert create_resp.status_code == 201
        item = create_resp.json()
        assert item["title"] == "Test Item"
        assert item["price"] == 9.99
        item_id = item["id"]

        # Get
        get_resp = await client.get(f"/api/v1/items/{item_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["id"] == item_id


@pytest.mark.asyncio
async def test_update_item():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        # Create first
        create_resp = await client.post(
            "/api/v1/items",
            json={"title": "Old Title", "price": 5.0},
        )
        item_id = create_resp.json()["id"]

        # Update
        update_resp = await client.put(
            f"/api/v1/items/{item_id}",
            json={"title": "New Title", "price": 19.99},
        )
        assert update_resp.status_code == 200
        assert update_resp.json()["title"] == "New Title"


@pytest.mark.asyncio
async def test_delete_item():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        create_resp = await client.post(
            "/api/v1/items",
            json={"title": "Delete Me", "price": 1.0},
        )
        item_id = create_resp.json()["id"]

        del_resp = await client.delete(f"/api/v1/items/{item_id}")
        assert del_resp.status_code == 204

        get_resp = await client.get(f"/api/v1/items/{item_id}")
        assert get_resp.status_code == 404


@pytest.mark.asyncio
async def test_get_nonexistent_item():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/items/99999")
    assert response.status_code == 404

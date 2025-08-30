import pytest
from httpx import AsyncClient, ASGITransport
from task_manager.app.main import app


@pytest.mark.asyncio
async def test_create_task():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        response = await ac.post("/tasks/", json={"title": "Test Task", "description": "Test description"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test description"
    assert "uuid" in data


@pytest.mark.asyncio
async def test_get_task_list():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        response = await ac.get("/tasks/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_update_task():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        create_resp = await ac.post("/tasks/", json={"title": "Old Title", "description": "Old desc"})
        task_uuid = create_resp.json()["uuid"]
        update_resp = await ac.put(
            f"/tasks/{task_uuid}",
            json={"title": "New Title", "description": "New desc", "status": "in_progress"}
        )

    assert update_resp.status_code == 200
    updated_data = update_resp.json()
    assert updated_data["title"] == "New Title"
    assert updated_data["description"] == "New desc"


@pytest.mark.asyncio
async def test_delete_task():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        create_resp = await ac.post("/tasks/", json={"title": "To Delete", "description": "Delete me"})
        task_uuid = create_resp.json()["uuid"]
        delete_resp = await ac.delete(f"/tasks/{task_uuid}")
    assert delete_resp.status_code == 200
    # Проверяем, что задачи больше нет
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        get_resp = await ac.get(f"/tasks/{task_uuid}")
    assert get_resp.status_code == 404

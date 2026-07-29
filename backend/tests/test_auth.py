import pytest
import asyncio
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_login_invalid_credentials(client):
    response = await client.post(
        "/api/v1/auth/login",
        json={"email": "invalid@email.com", "password": "wrong"},
    )
    assert response.status_code == 401


@pytest.mark.asyncio
async def test_register_and_login(client):
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@test.com",
            "password": "test123",
            "full_name": "Test User",
            "role": "admin",
            "school_id": "00000000-0000-0000-0000-000000000000",
        },
    )

    if register_response.status_code == 201:
        login_response = await client.post(
            "/api/v1/auth/login",
            json={"email": "test@test.com", "password": "test123"},
        )
        assert login_response.status_code == 200
        data = login_response.json()
        assert "access_token" in data
        assert "refresh_token" in data

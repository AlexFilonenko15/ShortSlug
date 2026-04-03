import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport

from main import app

from database.engine import engine
from database.models import Base

@pytest_asyncio.fixture(scope="function")
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)  



@pytest.mark.asyncio
async def test_post_url(setup_db):
    async with AsyncClient(transport=ASGITransport(app=app), base_url='https://test') as ac:
        response = await ac.post('/url', json={'url': 'https://example.com'})
        assert response.status_code == 200
        data = response.json()
        assert len(data['slug']) == 6

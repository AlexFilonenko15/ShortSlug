from fastapi import FastAPI, Depends

import uvicorn
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

from schemas import Long_url

from contextlib import asynccontextmanager

from database.engine import engine, get_session
from database.models import Base

from sqlalchemy.ext.asyncio import AsyncSession

from typing import Annotated 

from module import url_slug, generate_slug, get_url_by_slug

from starlette.responses import RedirectResponse

from fastapi.middleware.cors import CORSMiddleware

from fastapi.responses import FileResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) 
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://127.0.0.1:5500'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)


SessionDep = Annotated[AsyncSession, Depends(get_session)]


@app.get('/')
async def read_index():
    return FileResponse('index.html')

@app.post('/url')
async def post_url(url: Long_url, session: SessionDep):
    slug = generate_slug()
    await url_slug(url=url.url, session=session, slug=slug)
    return {'slug': slug} 



@app.get('/{slug}')
async def get_slug(slug: str, session: SessionDep):
    result = await get_url_by_slug(slug=slug, session=session)
    if not result:
        return {'status': 'not_found'}
    else:
        return RedirectResponse(url=result.url)


if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from string import ascii_letters, digits

import random

from database.engine import get_session
from database.models import Slugs


def generate_slug():
    letters = ascii_letters + digits
    slug = ""
    for i in range(6):
        slug += random.choice(letters)
    return slug

 
async def url_slug(url: str, session: AsyncSession, slug: str):
    query = Slugs(
        slug = slug,
        url = url
    )
    session.add(query)
    await session.commit()


async def get_url_by_slug(slug: str, session: AsyncSession):
    query = select(Slugs).where(Slugs.slug == slug)
    result = await session.execute(query)
    return result.scalar_one_or_none()





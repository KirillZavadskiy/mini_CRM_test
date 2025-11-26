from contextlib import asynccontextmanager

import aiosqlite

DATABASE_URL = "sqlite+aiosqlite:///./test.db"


@asynccontextmanager
async def get_db():
    db = await aiosqlite.connect("./test.db")
    try:
        yield db
    finally:
        await db.close()

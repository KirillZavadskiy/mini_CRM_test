from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.db_connect import get_db

main_router = APIRouter(tags=["main"])


@main_router.get("/")
async def successful_register(
    db: AsyncSession = Depends(get_db)
):
    return {"info": "Hello"}

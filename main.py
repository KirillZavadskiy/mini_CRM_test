from fastapi import FastAPI

from routers.urls import main_router

app = FastAPI()

app.include_router(router=main_router)

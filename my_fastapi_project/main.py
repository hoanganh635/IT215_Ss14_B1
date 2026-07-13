from fastapi import FastAPI
from app.routers.product import router
app=FastAPI()
app.include_router(router)

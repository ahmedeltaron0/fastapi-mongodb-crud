from fastapi import FastAPI

from app.db.database import Base, engine
from app.models.item_model import Item
from app.routers.item_router import router


Base.metadata.create_all(bind=engine)


app = FastAPI()


app.include_router(router)
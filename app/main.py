from fastapi import FastAPI

from app.routers.item_router import router as item_router


app = FastAPI(
    title="FastAPI MongoDB CRUD",
    description="CRUD API using FastAPI and MongoDB Atlas",
    version="1.0.0",
)


app.include_router(item_router)


@app.get("/")
def root():
    return {"message": "FastAPI MongoDB CRUD API is running"}
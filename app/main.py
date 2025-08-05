from fastapi import FastAPI
from .routers import users, products, orders
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce Backend"
)

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)

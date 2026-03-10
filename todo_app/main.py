from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database import Base, engine


import utils.transport
import utils.session
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Todo API", lifespan=lifespan)

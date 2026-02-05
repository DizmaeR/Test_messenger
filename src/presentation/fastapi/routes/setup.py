from fastapi import APIRouter, FastAPI
from src.presentation.fastapi.routes.chat.api import ROUTER as CHAT_ROUTER


def setup_routes(app: FastAPI):
    router = APIRouter()
    router.include_router(CHAT_ROUTER, tags=["User"])
    app.include_router(router)

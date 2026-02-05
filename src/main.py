from fastapi import FastAPI
from src.presentation.fastapi.routes.setup import setup_routes

app = FastAPI(
    title="Chat API",
    description="Chat API",
    version="1.0",
)
setup_routes(app)

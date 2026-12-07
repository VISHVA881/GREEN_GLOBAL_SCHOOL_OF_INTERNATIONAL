
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api import router
from core.errors import add_error_handlers

app = FastAPI(title="Auth Service")

add_error_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        f"http://{host}:{port}"
        for host in ("127.0.0.1", "localhost")
        for port in range(8001, 8009)
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Auth Service is running"}


@app.get("/health")
def health():
    return {"service": "auth", "status": "running"}


@app.get("/debug/routes")
def debug_routes():
    return [
        {
            "path": route.path,
            "methods": list(route.methods or [])
        }
        for route in app.routes
        if hasattr(route, "methods")
    ]

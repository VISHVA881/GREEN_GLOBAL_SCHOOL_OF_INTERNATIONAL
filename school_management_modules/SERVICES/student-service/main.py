from fastapi import FastAPI

from api import router
from core.errors import add_error_handlers

app = FastAPI(title="Student Service")
add_error_handlers(app)
app.include_router(router)


@app.get("/health")
def health():
    return {"service": "student", "status": "running"}

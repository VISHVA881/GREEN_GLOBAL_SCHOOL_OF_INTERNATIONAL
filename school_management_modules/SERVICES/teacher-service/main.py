from fastapi import FastAPI

from api import router
from core.errors import add_error_handlers

app = FastAPI(title="Teacher Service")
add_error_handlers(app)
app.include_router(router)


@app.get("/health")
def health():
    return {"service": "teacher", "status": "running"}

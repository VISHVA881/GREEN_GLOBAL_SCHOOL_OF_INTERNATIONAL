"""All requests come here and are forwarded to the right service."""
import os

import httpx
from fastapi import FastAPI, HTTPException, Request, Response

SERVICES = {
    "auth": 8001, "student": 8002, "teacher": 8003, "course": 8004,
    "attendance": 8005, "exam": 8006, "fees": 8007, "notification": 8008,
}

app = FastAPI(title="School API Gateway")


@app.get("/")
def home():
    return {name: f"http://127.0.0.1:{port}/docs" for name, port in SERVICES.items()}


@app.api_route("/{service}/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
async def forward(service: str, path: str, request: Request):
    if service not in SERVICES:
        raise HTTPException(404, "Unknown service")
    base = os.getenv(f"{service.upper()}_URL", f"http://127.0.0.1:{SERVICES[service]}")
    headers = {k: v for k, v in request.headers.items()
               if k.lower() in ("authorization", "content-type", "accept")}
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            reply = await client.request(
                request.method, f"{base}/{path}", params=request.query_params,
                headers=headers, content=await request.body(),
            )
    except httpx.HTTPError:
        raise HTTPException(503, f"{service} service is not available")
    return Response(reply.content, reply.status_code, media_type=reply.headers.get("content-type"))

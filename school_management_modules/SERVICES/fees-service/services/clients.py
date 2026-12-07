"""Calls to other microservices."""
import httpx
from fastapi import HTTPException


def call_service(url: str, user: dict):
    try:
        return httpx.get(url, headers={"Authorization": f"Bearer {user['token']}"}, timeout=5)
    except httpx.HTTPError:
        raise HTTPException(503, f"Cannot reach another service: {url}")


def check_exists(base_url: str, path: str, item_id: int, user: dict):
    """Make sure an ID that belongs to another service really exists."""
    response = call_service(f"{base_url}/{path}/{item_id}", user)
    if response.status_code == 404:
        raise HTTPException(400, f"ID {item_id} does not exist in {path}")
    if response.status_code != 200:
        raise HTTPException(502, f"Could not verify ID {item_id} in {path}")
    return response.json()


def get_my_profile(base_url: str, path: str, user: dict) -> dict:
    """Fetch the student or teacher record linked to the logged-in user."""
    response = call_service(f"{base_url}/{path}/me", user)
    if response.status_code == 404:
        raise HTTPException(404, "No profile is linked to your login")
    if response.status_code != 200:
        raise HTTPException(502, "Could not load your profile")
    return response.json()

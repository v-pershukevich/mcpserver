import os

import httpx

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:5000")
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise RuntimeError("API_KEY environment variable is required")

_client = httpx.AsyncClient(timeout=10.0)


def _headers() -> dict[str, str]:
    return {"X-Api-Key": API_KEY, "Content-Type": "application/json"}


async def get_all_goals() -> list[dict]:
    r = await _client.get(f"{API_BASE_URL}/api/goals", headers=_headers())
    r.raise_for_status()
    return r.json()


async def get_goal(goal_id: str) -> dict:
    r = await _client.get(f"{API_BASE_URL}/api/goals/{goal_id}", headers=_headers())
    r.raise_for_status()
    return r.json()


async def create_goal(title: str, description: str, status: str = "Planned", priority: int = 3) -> dict:
    payload = {"title": title, "description": description, "status": status, "priority": priority}
    r = await _client.post(f"{API_BASE_URL}/api/goals", headers=_headers(), json=payload)
    r.raise_for_status()
    return r.json()


async def update_goal(goal_id: str, **fields) -> dict:
    r = await _client.put(f"{API_BASE_URL}/api/goals/{goal_id}", headers=_headers(), json=fields)
    r.raise_for_status()
    return r.json()


async def delete_goal(goal_id: str) -> bool:
    r = await _client.delete(f"{API_BASE_URL}/api/goals/{goal_id}", headers=_headers())
    if r.status_code == 404:
        return False
    r.raise_for_status()
    return r.status_code == 204

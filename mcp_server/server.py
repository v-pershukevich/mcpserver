import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv

load_dotenv()  # must run before api_client is imported so API_KEY is available

from mcp.server.fastmcp import FastMCP
import httpx

import api_client as api

mcp = FastMCP("Learning Goals MCP Server")

_VALID_STATUSES = {"Planned", "InProgress", "Learned"}


def _api_error(e: Exception) -> str:
    """Return a human-readable error string, including the API response body when available."""
    if isinstance(e, httpx.HTTPStatusError):
        try:
            detail = e.response.json()
        except Exception:
            detail = e.response.text or str(e)
        return f"Error {e.response.status_code}: {json.dumps(detail, indent=2)}"
    return f"Error: {e}"


def _validate_goal_fields(
    priority: int | None = None,
    status: str | None = None,
) -> str | None:
    """Return an error message string if any field is invalid, else None."""
    if priority is not None and not (1 <= priority <= 5):
        return "Error: priority must be between 1 and 5 (1 = highest, 5 = lowest)."
    if status is not None and status not in _VALID_STATUSES:
        return f"Error: status must be one of: {', '.join(sorted(_VALID_STATUSES))}."
    return None


# ─── Tools ───────────────────────────────────────────────────────────────────

@mcp.tool()
async def get_learning_goal(goal_id: str) -> str:
    """Get a single learning goal by its ID."""
    try:
        return json.dumps(await api.get_goal(goal_id), indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.tool()
async def get_all_learning_goals() -> str:
    """Get all learning goals, ordered by priority."""
    try:
        return json.dumps(await api.get_all_goals(), indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.tool()
async def add_learning_goal(
    title: str,
    description: str,
    status: str = "Planned",
    priority: int = 3,
) -> str:
    """Add a new learning goal.

    status: Planned | InProgress | Learned
    priority: 1 (highest) to 5 (lowest)
    """
    if err := _validate_goal_fields(priority=priority, status=status):
        return err
    try:
        return json.dumps(await api.create_goal(title, description, status, priority), indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.tool()
async def update_learning_goal(
    goal_id: str,
    title: str | None = None,
    description: str | None = None,
    status: str | None = None,
    priority: int | None = None,
) -> str:
    """Update an existing learning goal. Only provided fields are changed."""
    if err := _validate_goal_fields(priority=priority, status=status):
        return err
    try:
        fields = {
            k: v for k, v in {
                "title": title,
                "description": description,
                "status": status,
                "priority": priority,
            }.items()
            if v is not None
        }
        return json.dumps(await api.update_goal(goal_id, **fields), indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.tool()
async def delete_learning_goal(goal_id: str) -> str:
    """Delete a learning goal by its ID."""
    try:
        success = await api.delete_goal(goal_id)
        return "Goal deleted successfully." if success else "Goal not found."
    except Exception as e:
        return _api_error(e)


# ─── Resources ───────────────────────────────────────────────────────────────

@mcp.resource("goals://all")
async def resource_all_goals() -> str:
    """All learning goals ordered by priority."""
    try:
        return json.dumps(await api.get_all_goals(), indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.resource("goals://learned")
async def resource_learned_goals() -> str:
    """Learning goals with status Learned."""
    try:
        goals = await api.get_all_goals()
        return json.dumps([g for g in goals if g.get("status") == "Learned"], indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.resource("goals://planned")
async def resource_planned_goals() -> str:
    """Learning goals with status Planned."""
    try:
        goals = await api.get_all_goals()
        return json.dumps([g for g in goals if g.get("status") == "Planned"], indent=2)
    except Exception as e:
        return _api_error(e)


@mcp.resource("goals://in-progress")
async def resource_in_progress_goals() -> str:
    """Learning goals currently in progress."""
    try:
        goals = await api.get_all_goals()
        return json.dumps([g for g in goals if g.get("status") == "InProgress"], indent=2)
    except Exception as e:
        return _api_error(e)


# ─── Prompts ─────────────────────────────────────────────────────────────────

@mcp.prompt()
async def weekly_plan() -> str:
    """Get an actionable weekly plan for the top 3 highest-priority learning goals."""
    try:
        goals = await api.get_all_goals()
    except Exception as e:
        return _api_error(e)
    active = [g for g in goals if g.get("status") != "Learned"]
    top3 = sorted(active, key=lambda g: g.get("priority", 5))[:3]

    return f"""You are a learning coach. Based on the following top-priority learning goals, create a focused weekly action plan.

Goals:
{json.dumps(top3, indent=2)}

Provide:
1. A one-line summary of each goal
2. 2-3 concrete actions for this week per goal
3. A measurable success criterion for each goal"""


@mcp.prompt()
async def prioritize_goals() -> str:
    """Review all ongoing learning goals and suggest a prioritized order with reasoning."""
    try:
        goals = await api.get_all_goals()
    except Exception as e:
        return _api_error(e)
    in_progress = [g for g in goals if g.get("status") == "InProgress"]
    planned = [g for g in goals if g.get("status") == "Planned"]

    return f"""You are a learning coach. Review the following learning goals and recommend an optimal prioritization.

In Progress:
{json.dumps(in_progress, indent=2)}

Planned:
{json.dumps(planned, indent=2)}

Analyze:
1. Which goals to prioritize and why
2. Dependencies or natural sequencing between goals
3. Any goals that could be deferred or dropped
4. Suggested updated priority numbers (1-5) for each goal"""


if __name__ == "__main__":
    mcp.run()

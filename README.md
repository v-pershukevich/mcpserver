# Learning Goals MCP System

A Learning Goals management system: C# REST API backend + Python MCP server + Claude Code integration.

## Prerequisites

- [.NET 8 SDK](https://dotnet.microsoft.com/download)
- Python 3.11+
- [Claude Code CLI](https://docs.anthropic.com/claude-code)

## Quick Start

### 1. Start the C# API

```bash
cd api
dotnet run
# API is now at http://localhost:5000
```

### 2. Set up the MCP server

```bash
cd mcp_server
pip install -r requirements.txt
cp .env.example .env   # required — API_KEY must be set or the server won't start
```

### 3. Register with Claude Code

```bash
claude mcp add learning-goals python mcp_server/server.py \
  --env API_BASE_URL=http://localhost:5000 \
  --env API_KEY=dev-api-key-12345
```

Restart Claude Code. The `learning-goals` MCP server will be available automatically.

## API Reference

All requests require the header `X-Api-Key: dev-api-key-12345`.

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/goals` | List all goals (ordered by priority) |
| `GET` | `/api/goals/{id}` | Get a goal by ID |
| `POST` | `/api/goals` | Create a goal |
| `PUT` | `/api/goals/{id}` | Update a goal (partial update) |
| `DELETE` | `/api/goals/{id}` | Delete a goal |

**POST/PUT body fields:**

| Field | Type | Values |
|-------|------|--------|
| `title` | string | required on create |
| `description` | string | optional |
| `status` | string | `Planned` \| `InProgress` \| `Learned` |
| `priority` | int | `1` (highest) … `5` (lowest) |

**Example:**
```bash
curl -X POST http://localhost:5000/api/goals \
  -H "X-Api-Key: dev-api-key-12345" \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn FastMCP","description":"Build MCP servers with Python","status":"InProgress","priority":1}'
```

## MCP Tools

Once registered, Claude can call these tools directly:

| Tool | Description |
|------|-------------|
| `get_all_learning_goals` | List all goals |
| `get_learning_goal` | Get goal by ID |
| `add_learning_goal` | Create a new goal |
| `update_learning_goal` | Update goal fields |
| `delete_learning_goal` | Delete a goal |

## MCP Resources

| URI | Description |
|-----|-------------|
| `goals://all` | All goals |
| `goals://planned` | Planned goals |
| `goals://in-progress` | In-progress goals |
| `goals://learned` | Completed goals |

## MCP Prompts

| Prompt | Description |
|--------|-------------|
| `weekly_plan` | Generates a weekly action plan for top-3 priority goals |
| `prioritize_goals` | Recommends a new prioritized ordering for all goals |

## Claude Code Skills

| Command | Description |
|---------|-------------|
| `/git-commit` | Generates a Conventional Commits message from `git diff --staged` |
| `/add-test` | Creates a pytest (Python) or xUnit (C#) test skeleton |

## Validating with MCP Inspector

> **Prerequisite:** `mcp_server/.env` must exist with `API_KEY` set — the server refuses to start without it. Copy it from the example if you haven't already: `cp .env.example .env`

1. Start the inspector:
```bash
cd mcp_server
mcp dev server.py
```
> If `mcp` is not found, add Python's Scripts directory to PATH:
> `python -c "import sys, os; print(os.path.join(sys.prefix, 'Scripts'))"`

2. Open the URL printed in the terminal (e.g. `http://localhost:6274`)
3. In the UI, set:
   - **Command**: `python`
   - **Arguments**: `server.py`
   - **Environment Variables**: `API_KEY=dev-api-key-12345`, `API_BASE_URL=http://localhost:5000`
4. Click **Connect**

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `API_BASE_URL` | `http://localhost:5000` | Base URL of the C# API |
| `API_KEY` | `dev-api-key-12345` | API authentication key |

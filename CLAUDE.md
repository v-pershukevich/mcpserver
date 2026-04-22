# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Learning Goals management system — three layers:

| Layer | Path | Tech |
|---|---|---|
| REST API | `api/` | C# .NET 8 controller-based API, in-memory storage |
| MCP Server | `mcp_server/` | Python, FastMCP |
| Claude tooling | `.claude/` | commands, agents, hooks, prompts, tools |

## Commands

### C# API
```bash
cd api && dotnet run      # http://localhost:5000
```

### Python MCP Server
```bash
cd mcp_server
pip install -r requirements.txt
python server.py          # stdio mode
mcp dev server.py         # MCP Inspector → open the URL printed in the terminal
                          # In UI: Command=python, Arguments=server.py, add API_KEY + API_BASE_URL env vars
```

### Code quality
```bash
ruff check mcp_server/
black mcp_server/
pytest mcp_server/tests/  # once tests/ exists
```

## Architecture

All API requests require `X-Api-Key` header. Key is in `api/appsettings.json` (`"ApiKey"`); MCP server reads it from `API_KEY` env var.

**Learning Goal model:** `id` · `title` · `description` · `status` (Planned | InProgress | Learned) · `priority` (1 highest – 5 lowest)

## Register MCP Server
```bash
claude mcp add learning-goals python mcp_server/server.py \
  --env API_BASE_URL=http://localhost:5000 \
  --env API_KEY=dev-api-key-12345
```

## .claude/ layout

| Folder | Contains |
|--------|----------|
| `commands/` | Slash-command skills (`/git-commit`, `/add-test`) |
| `agents/` | Sub-agents (`code-reviewer`, `test-writer`) |
| `hooks/` | Pre/post-edit hook scripts (wired in `settings.json`) |
| `prompts/` | Reusable prompt templates for planning tasks |
| `skills/` | Persistent capability descriptions for Claude (`debug-stack`, `manage-learning-goals`) |
| `tools/` | MCP tool & resource reference for this project |

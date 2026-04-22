---
name: debug-stack
description: Ability to diagnose issues across the full stack — C# API, Python MCP server, and Claude Code integration — by narrowing down which layer is failing.
---

When something isn't working, isolate the layer before suggesting a fix:

**Layer 1 — C# API**
Symptoms: 401, 404, 500 from direct HTTP calls.
Check: `cd api && dotnet run`, then test with `curl -H "X-Api-Key: dev-api-key-12345"`.
Common causes: API not running, wrong port, key mismatch between `appsettings.json` and request.

**Layer 2 — Python MCP Server**
Symptoms: tool calls fail or return "Error: ...".
Check: `cd mcp_server && python server.py` for import/startup errors. Verify `.env` has correct `API_BASE_URL` and `API_KEY`.
Common causes: `httpx` not installed (`pip install -r requirements.txt`), wrong `API_BASE_URL`, API not running.

**Layer 3 — Claude Code ↔ MCP integration**
Symptoms: tools not visible in Claude, "MCP server not connected".
Check: `claude mcp list` to confirm `learning-goals` is registered. Re-run the `claude mcp add` command if missing.
Common causes: server not re-registered after path changes, env vars not passed in `--env`.

Work top-down: confirm the API is healthy before debugging the MCP layer.

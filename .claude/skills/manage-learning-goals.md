---
name: manage-learning-goals
description: Ability to manage learning goals through the MCP tools — interpret natural language requests and map them to the correct tool calls with proper field values.
---

When a user asks anything about their learning goals (add, update, list, find, delete, mark done), apply this skill:

**Interpreting intent:**
- "add / new / create" → `add_learning_goal`
- "done / finished / completed / learned" → `update_learning_goal` with `status: "Learned"`
- "started / working on / in progress" → `update_learning_goal` with `status: "InProgress"`
- "show / list / what are" → `get_all_learning_goals` or the appropriate `goals://` resource
- "remove / delete / drop" → confirm first, then `delete_learning_goal`

**Defaults when user doesn't specify:**
- `status` → `Planned`
- `priority` → `3`

**Priority language mapping:**
- "urgent / top / most important" → `1`
- "low / someday / eventually" → `5`

Always show the updated or created goal after a write operation so the user can confirm.

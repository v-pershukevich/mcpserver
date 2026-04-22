# Learning Goals — MCP Tools & Resources

Available when the `learning-goals` MCP server is connected.

## Tools

| Tool | Key parameters | Description |
|------|---------------|-------------|
| `get_all_learning_goals` | — | All goals, ordered by priority |
| `get_learning_goal` | `goal_id` | Single goal by UUID |
| `add_learning_goal` | `title`, `description`, `status`, `priority` | Create a goal |
| `update_learning_goal` | `goal_id` + any field | Partial update |
| `delete_learning_goal` | `goal_id` | Delete a goal |

`status`: `Planned` \| `InProgress` \| `Learned`  
`priority`: `1` (highest) … `5` (lowest)

## Resources

| URI | Content |
|-----|---------|
| `goals://all` | All goals |
| `goals://planned` | Status = Planned |
| `goals://in-progress` | Status = InProgress |
| `goals://learned` | Status = Learned |

## MCP Prompts

| Name | Trigger when |
|------|-------------|
| `weekly_plan` | User asks for a weekly plan or "what to focus on this week" |
| `prioritize_goals` | User asks to re-order, rank, or prioritize goals |

# Weekly Plan Prompt

Generate a focused weekly action plan for the top 3 highest-priority active learning goals.

## Steps

1. Call `get_all_learning_goals` (or use `goals://all` resource) to fetch current goals
2. Filter out goals with status `Learned`
3. Take the top 3 sorted by `priority` (1 = highest)

## Output format

For each of the 3 goals:
- **Goal**: one-line summary
- **This week**: 2–3 concrete, actionable tasks
- **Done when**: one measurable success criterion

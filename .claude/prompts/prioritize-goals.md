# Prioritize Goals Prompt

Review all active learning goals and recommend an optimal priority ordering.

## Steps

1. Call `get_all_learning_goals` (or use `goals://all` resource) to fetch current goals
2. Separate into `InProgress` and `Planned` buckets

## Output format

- Which goals to move up/down and why
- Any natural sequencing or dependencies between goals
- Goals to consider deferring or dropping
- Suggested new `priority` value (1–5) for each goal, ready to apply via `update_learning_goal`

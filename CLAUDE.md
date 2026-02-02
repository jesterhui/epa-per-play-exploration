# Claude Code Guidelines

## Running Commands

Always use `uv` to run Python commands with the local virtual environment:

```bash
uv run pytest tests/
uv run python -m my_package
uv run ruff check .
```

The virtual environment is in the current directory (`.`). Do not use `python` or `pip` directly.

### Running Tests in Worktrees

When running tests in a git worktree, use `PYTHONPATH=src` to ensure the local worktree code is used:

```bash
PYTHONPATH=src uv run pytest tests/ -v
```

Without `PYTHONPATH=src`, tests may import from a different worktree's installed package instead of the local source.

## Git Commits

When creating git commits, always use the `/commit` skill.

## Parallel Task Implementation with Worktrees

When launching multiple task-implementer agents to work in parallel:

1. **Main agent creates worktrees first**: Before spawning subagents, create isolated worktrees for each task:
   ```bash
   git worktree add .worktrees/<ticket-id> -b <ticket-id>/<short-description> main
   ```
   Example: `git worktree add .worktrees/JAC-48 -b JAC-48/optimize-dataframe main`

2. **Pass worktree path to subagent**: When launching the task-implementer agent, include the worktree path in the prompt:
   ```
   Work in the worktree at: /path/to/.worktrees/<ticket-id>
   Implement ticket <ticket-id>: <ticket title>
   ```

3. **Subagents work within provided worktree**: Subagents should NOT create worktrees - they receive a pre-created worktree path and work entirely within it.

This separation ensures:
- Subagents don't need bash permissions for worktree creation
- The main agent controls worktree lifecycle
- Parallel execution works reliably

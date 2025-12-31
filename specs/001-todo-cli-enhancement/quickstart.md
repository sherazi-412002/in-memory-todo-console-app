# Quickstart Guide: Enhanced Todo CLI (In-Memory)

## Prerequisites
- Python 3.13+
- `uv` package manager

## Setup
1. Install dependencies using uv:
   ```bash
   uv sync
   ```

2. Run the application:
   ```bash
   uv run python src/cli/todo_app.py
   ```

## Available Commands
- `add` - Add a new task (prompts for title and description)
- `list` - Display all tasks in a Rich Table format
- `update <id>` - Update title or description of a task by ID
- `done <id>` - Mark a task as complete by ID
- `delete <id>` - Remove a task by ID
- `exit` - Close the application

## Example Usage
```
> add
Title: Buy groceries
Description: Need to buy milk and bread
Task added successfully with ID: 1

> list
┌─────┬────────┬──────────────┬─────────────────────────┐
│  ID │ Status │ Title        │ Description             │
├─────┼────────┼──────────────┼─────────────────────────┤
│   1 │   ○    │ Buy groceries│ Need to buy milk/bread  │
└─────┴────────┴──────────────┴─────────────────────────┘

> done 1
Task marked as complete successfully

> list
┌─────┬────────┬──────────────┬─────────────────────────┐
│  ID │ Status │ Title        │ Description             │
├─────┼────────┼──────────────┼─────────────────────────┤
│   1 │   ✓    │ Buy groceries│ Need to buy milk/bread  │
└─────┴────────┴──────────────┴─────────────────────────┘
```

## Architecture Overview
- **Models**: Task entity definition
- **Services**: Business logic for task operations
- **CLI**: Command handling and application flow
- **Lib**: Rich UI rendering functions
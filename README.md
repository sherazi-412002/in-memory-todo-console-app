# Enhanced Todo CLI (In-Memory)

A rich-featured command-line todo application with in-memory storage, built with Python and the Rich library for an enhanced user interface.

## Features

- **Add tasks** with title and description
- **List all tasks** in a formatted Rich table with status indicators
- **Update task** details (title/description)
- **Mark tasks as complete/incomplete**
- **Delete tasks** by ID
- **Persistent command loop** for continuous interaction
- **Rich UI** with tables, panels, and status indicators
- **Error handling** with clear error messages

## Requirements

- Python 3.13+
- uv package manager

## Installation

1. Install dependencies using uv:
   ```bash
   uv sync
   ```

## Usage

Run the application:
```bash
uv run python src/cli/todo_app.py
```

### Available Commands

- `add` - Add a new task (prompts for title and description)
- `list` - Display all tasks in a Rich Table format
- `update <id> [title|description] <new_value>` - Update a task's title or description by ID (e.g., `update 1 title "New Title"` or `update 1 description "New Description"`)
- `done <id>` - Mark a task as complete by ID
- `delete <id>` - Remove a task by ID
- `help` - Show available commands
- `exit` - Close the application

### Example Usage

```
> add
Enter task title: Buy groceries
Enter task description (optional): Need to buy milk and bread
Task added successfully with ID: 1

> list
┌─────────────────────────────────────────────────────────────────────────┐
│                                Todo List                                │
├───────────────┬────────┬──────────────────┬─────────────────────────────┤
│ ID            │ Status │ Title            │ Description                 │
├───────────────┼────────┼──────────────────┼─────────────────────────────┤
│ 1             │ ○      │ Buy groceries    │ Need to buy milk and bread  │
└───────────────┴────────┴──────────────────┴─────────────────────────────┘

> done 1
Task 1 marked as complete successfully.

> list
┌─────────────────────────────────────────────────────────────────────────┐
│                                Todo List                                │
├───────────────┬────────┬──────────────────┬─────────────────────────────┤
│ ID            │ Status │ Title            │ Description                 │
├───────────────┼────────┼──────────────────┼─────────────────────────────┤
│ 1             │ ✓      │ Buy groceries    │ Need to buy milk and bread  │
└───────────────┴────────┴──────────────────┴─────────────────────────────┘
```

## Architecture

The application follows a clean architecture pattern:

- **Models** (`src/models/`): Task entity definition
- **Services** (`src/services/`): Business logic for task operations
- **CLI** (`src/cli/`): Command-line interface and application flow
- **Lib** (`src/lib/`): Rich UI components and rendering functions

## Development

To run tests:
```bash
uv run pytest
```

## License

[Add your license here]
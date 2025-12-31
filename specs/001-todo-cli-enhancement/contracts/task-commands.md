# Task Management API Contracts

## CLI Command Contracts

### Add Task Command
- **Command**: `add`
- **Input**: Title (string), Description (string)
- **Output**: Success message with assigned ID
- **Error Cases**: Invalid input (empty title)

### List Tasks Command
- **Command**: `list`
- **Output**: Rich table with columns [ID, Status, Title, Description]
- **Status Display**: Green "✓" for complete, Red "○" for incomplete

### Update Task Command
- **Command**: `update <id>`
- **Input**: Task ID (integer), new Title/Description
- **Output**: Success message
- **Error Cases**: Invalid ID, non-existent task

### Done Task Command
- **Command**: `done <id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**: Invalid ID, non-existent task

### Delete Task Command
- **Command**: `delete <id>`
- **Input**: Task ID (integer)
- **Output**: Success message
- **Error Cases**: Invalid ID, non-existent task

### Exit Command
- **Command**: `exit`
- **Output**: Application termination
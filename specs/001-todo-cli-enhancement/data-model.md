# Data Model: Enhanced Todo CLI (In-Memory)

## Entity: Task

### Fields
- **id**: Integer (unique, auto-incremented)
  - Required: Yes
  - Validation: Must be a positive integer
  - Purpose: Unique identifier for the task
- **title**: String
  - Required: Yes
  - Validation: Non-empty string
  - Purpose: Brief description of the task
- **description**: String
  - Required: No
  - Validation: Can be empty string
  - Purpose: Detailed description of the task
- **status**: Boolean
  - Required: Yes
  - Default: False (incomplete)
  - Purpose: Indicates whether the task is complete or incomplete

### State Transitions
- **Incomplete → Complete**: When user executes "done" command on the task
- **Complete → Incomplete**: Not supported by requirements (one-way transition)

### Relationships
- No relationships with other entities (standalone entity)

### Validation Rules
- ID must be unique within the system
- Title must not be empty when creating a new task
- ID must auto-increment from the highest existing ID
- Task must exist before update/delete/done operations can be performed

### Example Instance
```
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, fruits",
  "status": false
}
```
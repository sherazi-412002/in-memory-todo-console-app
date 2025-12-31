from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a todo task with ID, title, description, and completion status.
    """
    id: int
    title: str
    description: str = ""
    status: bool = False  # False = incomplete, True = complete

    def __post_init__(self):
        """
        Validate the task after initialization.
        """
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Task ID must be a positive integer")

    def mark_complete(self):
        """
        Mark the task as complete.
        """
        self.status = True

    def mark_incomplete(self):
        """
        Mark the task as incomplete.
        """
        self.status = False

    def update_details(self, title: Optional[str] = None, description: Optional[str] = None):
        """
        Update task details.

        Args:
            title: New title (if provided)
            description: New description (if provided)
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            self.title = title.strip()

        if description is not None:
            self.description = description.strip() if description else ""
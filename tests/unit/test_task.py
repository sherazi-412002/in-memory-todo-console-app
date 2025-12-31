import pytest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'src'))

from models.task import Task


class TestTask:
    """Test cases for Task class."""

    def test_task_creation_valid(self):
        """Test that a task can be created with valid parameters."""
        task = Task(id=1, title="Test Task", description="Test Description", status=False)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == False

    def test_task_creation_with_defaults(self):
        """Test that a task can be created with default values."""
        task = Task(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.status == False

    def test_task_creation_invalid_title(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(id=1, title="")

    def test_task_creation_invalid_id_negative(self):
        """Test that creating a task with negative ID raises ValueError."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=-1, title="Test Task")

    def test_task_creation_invalid_id_zero(self):
        """Test that creating a task with zero ID raises ValueError."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id=0, title="Test Task")

    def test_task_creation_invalid_id_non_integer(self):
        """Test that creating a task with non-integer ID raises ValueError."""
        with pytest.raises(ValueError, match="Task ID must be a positive integer"):
            Task(id="invalid", title="Test Task")

    def test_mark_complete(self):
        """Test that a task can be marked as complete."""
        task = Task(id=1, title="Test Task", status=False)
        assert task.status == False
        task.mark_complete()
        assert task.status == True

    def test_mark_incomplete(self):
        """Test that a task can be marked as incomplete."""
        task = Task(id=1, title="Test Task", status=True)
        assert task.status == True
        task.mark_incomplete()
        assert task.status == False

    def test_update_details_title(self):
        """Test that task title can be updated."""
        task = Task(id=1, title="Original Title", description="Original Description")
        assert task.title == "Original Title"
        task.update_details(title="New Title")
        assert task.title == "New Title"

    def test_update_details_description(self):
        """Test that task description can be updated."""
        task = Task(id=1, title="Test Title", description="Original Description")
        assert task.description == "Original Description"
        task.update_details(description="New Description")
        assert task.description == "New Description"

    def test_update_details_both(self):
        """Test that both title and description can be updated."""
        task = Task(id=1, title="Original Title", description="Original Description")
        assert task.title == "Original Title"
        assert task.description == "Original Description"
        task.update_details(title="New Title", description="New Description")
        assert task.title == "New Title"
        assert task.description == "New Description"

    def test_update_details_empty_title(self):
        """Test that updating with empty title raises ValueError."""
        task = Task(id=1, title="Test Title")
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task.update_details(title="")

    def test_update_details_none_values(self):
        """Test that updating with None values doesn't change the fields."""
        task = Task(id=1, title="Original Title", description="Original Description")
        task.update_details(title=None, description=None)
        assert task.title == "Original Title"
        assert task.description == "Original Description"

    def test_update_details_empty_description(self):
        """Test that updating with empty description sets it to empty string."""
        task = Task(id=1, title="Test Title", description="Original Description")
        task.update_details(description="")
        assert task.description == ""
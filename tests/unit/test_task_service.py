import pytest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'src'))

from services.task_service import TaskService
from models.task import Task


class TestTaskService:
    """Test cases for TaskService class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.service = TaskService()

    def test_initial_state(self):
        """Test that the service starts with empty tasks and ID 1."""
        assert len(self.service.get_all_tasks()) == 0
        assert self.service.get_next_id() == 1

    def test_add_task(self):
        """Test that tasks can be added."""
        task = self.service.add_task("Test Title", "Test Description")
        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.status == False

    def test_add_multiple_tasks(self):
        """Test that multiple tasks get auto-incremented IDs."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_get_all_tasks(self):
        """Test that all tasks can be retrieved."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        tasks = self.service.get_all_tasks()

        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 2

    def test_get_task_by_id_found(self):
        """Test that a task can be retrieved by ID."""
        original_task = self.service.add_task("Test Task")
        retrieved_task = self.service.get_task_by_id(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title

    def test_get_task_by_id_not_found(self):
        """Test that None is returned for non-existent task ID."""
        self.service.add_task("Test Task")
        retrieved_task = self.service.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_title(self):
        """Test that a task's title can be updated."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, title="New Title")

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"

    def test_update_task_description(self):
        """Test that a task's description can be updated."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, description="New Description")

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Original Title"
        assert updated_task.description == "New Description"

    def test_update_task_both(self):
        """Test that both title and description can be updated."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, title="New Title", description="New Description")

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_not_found(self):
        """Test that updating a non-existent task returns False."""
        success = self.service.update_task(999, title="New Title")
        assert success is False

    def test_mark_task_complete(self):
        """Test that a task can be marked as complete."""
        task = self.service.add_task("Test Task", "Test Description")
        assert task.status is False

        success = self.service.mark_task_complete(task.id)
        assert success is True

        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.status is True

    def test_mark_task_complete_not_found(self):
        """Test that marking a non-existent task complete returns False."""
        success = self.service.mark_task_complete(999)
        assert success is False

    def test_mark_task_incomplete(self):
        """Test that a task can be marked as incomplete."""
        task = self.service.add_task("Test Task", "Test Description")
        assert task.status is False

        # First mark as complete
        self.service.mark_task_complete(task.id)
        task_after_mark = self.service.get_task_by_id(task.id)
        assert task_after_mark.status is True  # The stored task is now complete

        success = self.service.mark_task_incomplete(task.id)
        assert success is True

        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.status is False

    def test_mark_task_incomplete_not_found(self):
        """Test that marking a non-existent task incomplete returns False."""
        success = self.service.mark_task_incomplete(999)
        assert success is False

    def test_delete_task_success(self):
        """Test that a task can be deleted."""
        task = self.service.add_task("Test Task")
        all_tasks_before = self.service.get_all_tasks()
        assert len(all_tasks_before) == 1

        success = self.service.delete_task(task.id)
        assert success is True

        all_tasks_after = self.service.get_all_tasks()
        assert len(all_tasks_after) == 0

    def test_delete_task_not_found(self):
        """Test that deleting a non-existent task returns False."""
        success = self.service.delete_task(999)
        assert success is False

    def test_task_validation_on_add(self):
        """Test that task validation is enforced when adding tasks."""
        with pytest.raises(ValueError):
            self.service.add_task("")
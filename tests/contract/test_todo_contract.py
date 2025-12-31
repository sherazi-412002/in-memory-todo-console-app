import pytest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'src'))

from cli.todo_app import TodoApp
from services.task_service import TaskService
from models.task import Task
from lib.ui import UIComponents


class TestTodoContract:
    """Contract tests to ensure the application follows expected interfaces."""

    def test_todo_app_interface(self):
        """Test that TodoApp has expected methods."""
        app = TodoApp()

        # Check that required methods exist
        assert hasattr(app, 'run')
        assert hasattr(app, 'handle_add')
        assert hasattr(app, 'handle_list')
        assert hasattr(app, 'handle_update')
        assert hasattr(app, 'handle_done')
        assert hasattr(app, 'handle_delete')
        assert hasattr(app, 'show_help')
        assert hasattr(app, 'handle_exit')

        # Check that methods are callable
        assert callable(getattr(app, 'run'))
        assert callable(getattr(app, 'handle_add'))
        assert callable(getattr(app, 'handle_list'))
        assert callable(getattr(app, 'handle_update'))
        assert callable(getattr(app, 'handle_done'))
        assert callable(getattr(app, 'handle_delete'))
        assert callable(getattr(app, 'show_help'))
        assert callable(getattr(app, 'handle_exit'))

    def test_task_service_interface(self):
        """Test that TaskService has expected methods."""
        service = TaskService()

        # Check that required methods exist
        assert hasattr(service, 'add_task')
        assert hasattr(service, 'get_all_tasks')
        assert hasattr(service, 'get_task_by_id')
        assert hasattr(service, 'update_task')
        assert hasattr(service, 'mark_task_complete')
        assert hasattr(service, 'mark_task_incomplete')
        assert hasattr(service, 'delete_task')
        assert hasattr(service, 'get_next_id')

        # Check that methods are callable
        assert callable(getattr(service, 'add_task'))
        assert callable(getattr(service, 'get_all_tasks'))
        assert callable(getattr(service, 'get_task_by_id'))
        assert callable(getattr(service, 'update_task'))
        assert callable(getattr(service, 'mark_task_complete'))
        assert callable(getattr(service, 'mark_task_incomplete'))
        assert callable(getattr(service, 'delete_task'))
        assert callable(getattr(service, 'get_next_id'))

    def test_task_interface(self):
        """Test that Task has expected attributes and methods."""
        task = Task(id=1, title="Test Title")

        # Check that required attributes exist
        assert hasattr(task, 'id')
        assert hasattr(task, 'title')
        assert hasattr(task, 'description')
        assert hasattr(task, 'status')

        # Check that required methods exist
        assert hasattr(task, 'mark_complete')
        assert hasattr(task, 'mark_incomplete')
        assert hasattr(task, 'update_details')

        # Check that methods are callable
        assert callable(getattr(task, 'mark_complete'))
        assert callable(getattr(task, 'mark_incomplete'))
        assert callable(getattr(task, 'update_details'))

    def test_ui_components_interface(self):
        """Test that UIComponents has expected methods."""
        ui = UIComponents()

        # Check that required methods exist
        assert hasattr(ui, 'display_tasks_table')
        assert hasattr(ui, 'display_success_message')
        assert hasattr(ui, 'display_error_message')
        assert hasattr(ui, 'display_deletion_success_message')
        assert hasattr(ui, 'display_invalid_id_error')
        assert hasattr(ui, 'display_message')
        assert hasattr(ui, 'display_welcome_message')
        assert hasattr(ui, 'get_user_input')

        # Check that methods are callable
        assert callable(getattr(ui, 'display_tasks_table'))
        assert callable(getattr(ui, 'display_success_message'))
        assert callable(getattr(ui, 'display_error_message'))
        assert callable(getattr(ui, 'display_deletion_success_message'))
        assert callable(getattr(ui, 'display_invalid_id_error'))
        assert callable(getattr(ui, 'display_message'))
        assert callable(getattr(ui, 'display_welcome_message'))
        assert callable(getattr(ui, 'get_user_input'))

    def test_task_creation_contract(self):
        """Test that Task can be created with required parameters."""
        # Should work with required parameters only
        task1 = Task(id=1, title="Test Title")
        assert task1.id == 1
        assert task1.title == "Test Title"
        assert task1.description == ""
        assert task1.status is False

        # Should work with all parameters
        task2 = Task(id=2, title="Test Title", description="Test Description", status=True)
        assert task2.id == 2
        assert task2.title == "Test Title"
        assert task2.description == "Test Description"
        assert task2.status is True

    def test_task_service_creation_contract(self):
        """Test that TaskService can be created and initialized properly."""
        service = TaskService()

        # Should start with empty tasks
        tasks = service.get_all_tasks()
        assert isinstance(tasks, list)
        assert len(tasks) == 0

        # Should start with next_id = 1
        assert service.get_next_id() == 1

    def test_todo_app_creation_contract(self):
        """Test that TodoApp can be created and initialized properly."""
        app = TodoApp()

        # Should have required components
        assert hasattr(app, 'task_service')
        assert hasattr(app, 'ui')

        # Components should be of correct types
        # Check that the attributes exist and are not None
        assert app.task_service is not None
        assert app.ui is not None

    def test_task_service_contract_add_task(self):
        """Test that TaskService.add_task follows the expected contract."""
        service = TaskService()

        # Method should exist and be callable
        assert callable(service.add_task)

        # Should accept title and optional description
        task = service.add_task("Test Title")
        # Check that the returned object has the expected attributes
        assert hasattr(task, 'id')
        assert hasattr(task, 'title')
        assert hasattr(task, 'description')
        assert hasattr(task, 'status')
        assert task.title == "Test Title"

        task_with_desc = service.add_task("Test Title", "Test Description")
        # Check that the returned object has the expected attributes
        assert hasattr(task_with_desc, 'id')
        assert hasattr(task_with_desc, 'title')
        assert hasattr(task_with_desc, 'description')
        assert hasattr(task_with_desc, 'status')
        assert task_with_desc.title == "Test Title"
        assert task_with_desc.description == "Test Description"

    def test_task_service_contract_get_all_tasks(self):
        """Test that TaskService.get_all_tasks follows the expected contract."""
        service = TaskService()

        # Method should exist and be callable
        assert callable(service.get_all_tasks)

        # Should return a list
        tasks = service.get_all_tasks()
        assert isinstance(tasks, list)

        # Should initially be empty
        assert len(tasks) == 0

        # After adding tasks, should return them
        service.add_task("Task 1")
        service.add_task("Task 2")
        tasks = service.get_all_tasks()
        assert len(tasks) == 2
        # Check that each task has the expected attributes
        for task in tasks:
            assert hasattr(task, 'id')
            assert hasattr(task, 'title')
            assert hasattr(task, 'description')
            assert hasattr(task, 'status')

    def test_task_service_contract_get_task_by_id(self):
        """Test that TaskService.get_task_by_id follows the expected contract."""
        service = TaskService()

        # Method should exist and be callable
        assert callable(service.get_task_by_id)

        # Should return None for non-existent task
        task = service.get_task_by_id(999)
        assert task is None

        # Should return the correct task when it exists
        added_task = service.add_task("Test Task")
        retrieved_task = service.get_task_by_id(added_task.id)
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
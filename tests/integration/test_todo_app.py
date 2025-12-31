import pytest
import sys
import os
from unittest.mock import patch, Mock

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'src'))

from cli.todo_app import TodoApp
from services.task_service import TaskService
from lib.ui import UIComponents


class TestTodoAppIntegration:
    """Integration tests for the TodoApp class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.app = TodoApp()

    def test_app_initialization(self):
        """Test that the app initializes with required components."""
        assert isinstance(self.app.task_service, TaskService)
        assert isinstance(self.app.ui, UIComponents)

    def test_add_task_flow(self):
        """Test the complete flow of adding a task."""
        # Mock the UI input/output
        with patch.object(self.app.ui.console, 'input', side_effect=["Test Title", "Test Description"]):
            with patch.object(self.app.ui.console, 'print'):
                # Reset the service for this test
                self.app.task_service = TaskService()

                # Call handle_add method
                self.app.handle_add()

                # Verify that a task was added
                tasks = self.app.task_service.get_all_tasks()
                assert len(tasks) == 1
                assert tasks[0].title == "Test Title"
                assert tasks[0].description == "Test Description"

    def test_list_tasks_flow(self):
        """Test the complete flow of listing tasks."""
        # Add a task first
        self.app.task_service.add_task("Test Task", "Test Description")

        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call handle_list method
            self.app.handle_list()
            # This should execute without error

    def test_update_task_flow(self):
        """Test the complete flow of updating a task."""
        # Add a task first
        task = self.app.task_service.add_task("Original Title", "Original Description")

        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call handle_update method
            command = f"update {task.id} title Updated Title"
            self.app.handle_update(command)

            # Verify that the task was updated
            updated_task = self.app.task_service.get_task_by_id(task.id)
            assert updated_task.title == "Updated Title"
            assert updated_task.description == "Original Description"

    def test_done_task_flow(self):
        """Test the complete flow of marking a task as done."""
        # Add a task first
        task = self.app.task_service.add_task("Test Task", "Test Description")
        assert task.status == False

        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call handle_done method
            command = f"done {task.id}"
            self.app.handle_done(command)

            # Verify that the task was marked as complete
            updated_task = self.app.task_service.get_task_by_id(task.id)
            assert updated_task.status == True

    def test_delete_task_flow(self):
        """Test the complete flow of deleting a task."""
        # Add a task first
        task = self.app.task_service.add_task("Test Task", "Test Description")

        # Verify the task exists
        tasks_before = self.app.task_service.get_all_tasks()
        assert len(tasks_before) == 1

        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call handle_delete method
            command = f"delete {task.id}"
            self.app.handle_delete(command)

            # Verify that the task was deleted
            tasks_after = self.app.task_service.get_all_tasks()
            assert len(tasks_after) == 0

    def test_help_command_flow(self):
        """Test the complete flow of showing help."""
        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call show_help method
            self.app.show_help()
            # This should execute without error

    def test_exit_command_flow(self):
        """Test the complete flow of exiting the application."""
        # Mock the UI output
        with patch.object(self.app.ui.console, 'print'):
            # Call handle_exit method - this will call sys.exit(0)
            with pytest.raises(SystemExit) as exc_info:
                self.app.handle_exit()
            assert exc_info.value.code == 0

    def test_command_routing_add(self):
        """Test that the main command routing handles 'add' command."""
        # Mock user input to be 'add' and then 'exit'
        original_input = self.app.ui.get_user_input
        with patch.object(self.app.ui, 'get_user_input', side_effect=['add', 'exit']):
            # Mock the add method to avoid actual user input
            with patch.object(self.app, 'handle_add') as mock_add:
                with patch.object(self.app.ui.console, 'print'):
                    # Patch sys.exit to prevent the app from actually exiting
                    with patch('sys.exit'):
                        try:
                            self.app.run()
                        except:
                            pass  # Expected since we're patching sys.exit and the loop
                    mock_add.assert_called_once()

    def test_command_routing_list(self):
        """Test that the main command routing handles 'list' command."""
        # Mock user input to be 'list' and then 'exit'
        with patch.object(self.app.ui, 'get_user_input', side_effect=['list', 'exit']):
            with patch.object(self.app, 'handle_list') as mock_list:
                with patch.object(self.app.ui.console, 'print'):
                    with patch('sys.exit'):
                        try:
                            self.app.run()
                        except:
                            pass
                    mock_list.assert_called_once()

    def test_command_routing_help(self):
        """Test that the main command routing handles 'help' command."""
        # Mock user input to be 'help' and then 'exit'
        with patch.object(self.app.ui, 'get_user_input', side_effect=['help', 'exit']):
            with patch.object(self.app, 'show_help') as mock_help:
                with patch.object(self.app.ui.console, 'print'):
                    with patch('sys.exit'):
                        try:
                            self.app.run()
                        except:
                            pass
                    mock_help.assert_called_once()

    def test_command_routing_invalid_command(self):
        """Test that the main command routing handles invalid commands."""
        # Mock user input to be an invalid command and then 'exit'
        with patch.object(self.app.ui, 'get_user_input', side_effect=['invalid_command', 'exit']):
            with patch.object(self.app.ui, 'display_error_message') as mock_error:
                with patch.object(self.app.ui.console, 'print'):
                    with patch('sys.exit'):
                        try:
                            self.app.run()
                        except:
                            pass
                    # Check that an error message was displayed
                    assert mock_error.called
import pytest
import sys
import os
from unittest.mock import Mock, patch

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'src'))

from lib.ui import UIComponents


class TestUIComponents:
    """Test cases for UIComponents class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.ui = UIComponents()

    def test_display_tasks_table(self):
        """Test that tasks table can be displayed without error."""
        # Mock Task objects for testing
        with patch.object(self.ui.console, 'print'):
            # Create mock tasks (we'll test with a simple list)
            mock_task = Mock()
            mock_task.id = 1
            mock_task.title = "Test Task"
            mock_task.description = "Test Description"
            mock_task.status = False

            tasks = [mock_task]
            self.ui.display_tasks_table(tasks)
            # The method should execute without error

    def test_display_success_message(self):
        """Test that success messages are displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_success_message("Test success message")
            # The method should execute without error

    def test_display_error_message(self):
        """Test that error messages are displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_error_message("Test error message")
            # The method should execute without error

    def test_display_deletion_success_message(self):
        """Test that deletion success messages are displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_deletion_success_message("Test deletion message")
            # The method should execute without error

    def test_display_invalid_id_error(self):
        """Test that invalid ID error messages are displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_invalid_id_error(1)
            # The method should execute without error

    def test_display_message(self):
        """Test that general messages are displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_message("Test general message")
            # The method should execute without error

    def test_display_welcome_message(self):
        """Test that welcome message is displayed properly."""
        with patch.object(self.ui.console, 'print'):
            self.ui.display_welcome_message()
            # The method should execute without error

    def test_get_user_input(self):
        """Test that user input can be retrieved."""
        with patch.object(self.ui.console, 'input', return_value="test input"):
            result = self.ui.get_user_input("Enter value: ")
            assert result == "test input"
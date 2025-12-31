import sys
import os
# Add the project root to the Python path to allow imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.task_service import TaskService
from lib.ui import UIComponents
from typing import List


class TodoApp:
    """
    Main CLI application for the todo app with command loop.
    """
    def __init__(self):
        self.task_service = TaskService()
        self.ui = UIComponents()

    def run(self):
        """
        Run the main application loop.
        """
        self.ui.display_welcome_message()
        print("Type 'help' for available commands or 'exit' to quit.")

        while True:
            try:
                user_input = self.ui.get_user_input("\n> ").strip()
                command = user_input.lower()

                if command == 'exit':
                    self.handle_exit()
                elif command == 'help':
                    self.show_help()
                elif command == 'add':
                    self.handle_add()
                elif command == 'list':
                    self.handle_list()
                elif command.startswith('update'):
                    self.handle_update(user_input)  # Use original input to preserve case
                elif command.startswith('done'):
                    self.handle_done(user_input)    # Use original input to preserve case
                elif command.startswith('delete'):
                    self.handle_delete(user_input)  # Use original input to preserve case
                else:
                    self.ui.display_error_message(f"Unknown command: {command}. Type 'help' for available commands.")

            except KeyboardInterrupt:
                self.handle_exit()
            except EOFError:
                self.handle_exit()

    def handle_add(self):
        """
        Handle the add command to create a new task.
        """
        try:
            title = self.ui.get_user_input("Enter task title: ").strip()
            if not title:
                self.ui.display_error_message("Task title cannot be empty.")
                return

            description = self.ui.get_user_input("Enter task description (optional): ").strip()

            task = self.task_service.add_task(title, description)
            self.ui.display_success_message(f"Task added successfully with ID: {task.id}")
        except Exception as e:
            self.ui.display_error_message(f"Error adding task: {str(e)}")

    def handle_list(self):
        """
        Handle the list command to display all tasks.
        """
        try:
            tasks = self.task_service.get_all_tasks()
            if not tasks:
                self.ui.display_message("No tasks found.")
            else:
                self.ui.display_tasks_table(tasks)
        except Exception as e:
            self.ui.display_error_message(f"Error listing tasks: {str(e)}")

    def handle_update(self, command: str):
        """
        Handle the update command to modify a task.
        """
        try:
            parts = command.split(' ', 3)
            if len(parts) < 2:
                self.ui.display_error_message("Usage: update <id> [title|description] <new_value>")
                return

            try:
                task_id = int(parts[1])
            except ValueError:
                self.ui.display_error_message("Task ID must be a number.")
                return

            if len(parts) < 3:
                self.ui.display_error_message("Usage: update <id> [title|description] <new_value>")
                return

            # Determine what to update based on the command structure
            if len(parts) == 3:
                # If only 3 parts, assume it's updating the title
                new_title = parts[2]
                success = self.task_service.update_task(task_id, title=new_title, description=None)
            elif len(parts) == 4:
                # If 4 parts, the third part is the field type (title/description)
                field_type = parts[2].lower()
                new_value = parts[3]

                if field_type == "title":
                    success = self.task_service.update_task(task_id, title=new_value, description=None)
                elif field_type == "description":
                    success = self.task_service.update_task(task_id, title=None, description=new_value)
                else:
                    self.ui.display_error_message("Field type must be 'title' or 'description'. Usage: update <id> [title|description] <new_value>")
                    return
            else:
                self.ui.display_error_message("Usage: update <id> [title|description] <new_value>")
                return

            if success:
                self.ui.display_success_message(f"Task {task_id} updated successfully.")
            else:
                self.ui.display_invalid_id_error(task_id)
        except Exception as e:
            self.ui.display_error_message(f"Error updating task: {str(e)}")

    def handle_done(self, command: str):
        """
        Handle the done command to mark a task as complete.
        """
        try:
            parts = command.split(' ', 1)
            if len(parts) < 2:
                self.ui.display_error_message("Usage: done <id>")
                return

            try:
                task_id = int(parts[1])
            except ValueError:
                self.ui.display_error_message("Task ID must be a number.")
                return

            success = self.task_service.mark_task_complete(task_id)
            if success:
                self.ui.display_success_message(f"Task {task_id} marked as complete.")
            else:
                self.ui.display_invalid_id_error(task_id)
        except Exception as e:
            self.ui.display_error_message(f"Error marking task as complete: {str(e)}")

    def handle_delete(self, command: str):
        """
        Handle the delete command to remove a task.
        """
        try:
            parts = command.split(' ', 1)
            if len(parts) < 2:
                self.ui.display_error_message("Usage: delete <id>")
                return

            try:
                task_id = int(parts[1])
            except ValueError:
                self.ui.display_error_message("Task ID must be a number.")
                return

            success = self.task_service.delete_task(task_id)
            if success:
                self.ui.display_deletion_success_message(f"Task {task_id} deleted successfully.")
            else:
                self.ui.display_invalid_id_error(task_id)
        except Exception as e:
            self.ui.display_error_message(f"Error deleting task: {str(e)}")

    def show_help(self):
        """
        Display help information with available commands.
        """
        help_text = """
[bright_yellow]Available commands:[/bright_yellow]
  [cyan]add       [/cyan]- Add a new task
  [cyan]list      [/cyan]- List all tasks
  [cyan]update    [/cyan]- Update a task (usage: update <id> [title|description] <new_value>)
  [cyan]done      [/cyan]- Mark a task as complete (usage: done <id>)
  [cyan]delete    [/cyan]- Delete a task (usage: delete <id>)
  [cyan]help      [/cyan]- Show this help message
  [cyan]exit      [/cyan]- Exit the application
        """
        self.ui.console.print(help_text.strip())

    def handle_exit(self):
        """
        Handle the exit command to close the application.
        """
        self.ui.display_message("Thank you for using our application.")
        sys.exit(0)


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
A simple CLI-based todo application.

This module provides a command-line interface for managing tasks with
add, list, update, delete, and done commands.
"""

import argparse
import sys
from typing import Optional


class Task:
    """Represents a single task with ID, title, description, and status."""

    def __init__(
        self,
        task_id: int,
        title: str,
        description: str = "",
        done: bool = False
    ) -> None:
        """
        Initialize a new task.

        Args:
            task_id: Unique identifier for the task
            title: Task title
            description: Optional task description
            done: Completion status (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.done = done

    def __repr__(self) -> str:
        """Return string representation of the task."""
        status = "✓" if self.done else " "
        desc = f" - {self.description}" if self.description else ""
        return f"[{status}] {self.id}. {self.title}{desc}"


class TaskManager:
    """Manages in-memory storage and operations for tasks."""

    def __init__(self) -> None:
        """Initialize the task manager with empty storage."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """
        Add a new task.

        Args:
            title: Task title
            description: Optional task description

        Returns:
            The newly created Task object
        """
        task = Task(self.next_id, title, description)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def list_tasks(self, show_all: bool = False) -> list[Task]:
        """
        List tasks.

        Args:
            show_all: If True, show all tasks; if False, show incomplete only

        Returns:
            List of Task objects matching the filter criteria
        """
        if show_all:
            return list(self.tasks.values())
        return [task for task in self.tasks.values() if not task.done]

    def update(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task object, or None if task not found
        """
        task = self.tasks.get(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def delete(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def done(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as done (toggle completion status).

        Args:
            task_id: ID of the task to mark as done

        Returns:
            The updated Task object, or None if task not found
        """
        task = self.tasks.get(task_id)
        if task is None:
            return None

        task.done = not task.done
        return task


def main() -> None:
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description="A simple CLI todo application"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument(
        "--description",
        default="",
        help="Task description"
    )

    # List command
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument(
        "--all",
        action="store_true",
        help="Show all tasks (including completed)"
    )

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("--title", help="New task title")
    update_parser.add_argument("--description", help="New task description")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    # Done command
    done_parser = subparsers.add_parser(
        "done",
        help="Toggle task completion status"
    )
    done_parser.add_argument("id", type=int, help="Task ID")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Initialize task manager
    manager = TaskManager()

    # Execute commands
    if args.command == "add":
        task = manager.add(args.title, args.description)
        print(f"Added task: {task}")

    elif args.command == "list":
        tasks = manager.list_tasks(show_all=args.all)
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(task)

    elif args.command == "update":
        if args.title is None and args.description is None:
            print("Error: Provide at least --title or --description to update")
            sys.exit(1)

        task = manager.update(args.id, args.title, args.description)
        if task is None:
            print(f"Error: Task {args.id} not found")
            sys.exit(1)
        print(f"Updated task: {task}")

    elif args.command == "delete":
        if manager.delete(args.id):
            print(f"Deleted task {args.id}")
        else:
            print(f"Error: Task {args.id} not found")
            sys.exit(1)

    elif args.command == "done":
        task = manager.done(args.id)
        if task is None:
            print(f"Error: Task {args.id} not found")
            sys.exit(1)
        status = "completed" if task.done else "incomplete"
        print(f"Task {args.id} marked as {status}")


if __name__ == "__main__":
    main()
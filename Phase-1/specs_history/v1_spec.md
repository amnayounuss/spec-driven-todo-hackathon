# Spec: Phase 1 - In-Memory Python Todo CLI

## Goal
Build a Python-based Command Line Interface (CLI) Todo application using Spec-Driven Development.

## Requirements
1. **Language:** Python 3.x
2. **Storage:** In-memory (Data should be stored in a list or dictionary while the app is running).
3. **Core Features:**
   - **Add Task:** User can input a task description.
   - **View Tasks:** Display a numbered list of all tasks with their status (Pending/Done).
   - **Mark Done:** User can provide the task number to mark it as completed.
   - **Delete Task:** User can remove a task by its number.
   - **Exit:** Option to close the application.

## User Flow
- The app should start with a welcome message.
- It should show a menu of options (1-5).
- After every action, it should return to the main menu until the user chooses to exit.
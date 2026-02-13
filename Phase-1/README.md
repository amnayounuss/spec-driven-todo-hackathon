# Todo CLI Application

A simple, efficient command-line todo application built with Spec-Driven Development (SDD) methodology.

## 📋 Project Overview

**Phase 1: In-Memory CLI Implementation**

This project implements a minimal viable product (MVP) for task management through a command-line interface. All tasks are stored in memory during runtime, providing a foundation for future persistence features.

### Objective

Build a functional CLI todo application that allows users to:
- Add tasks with titles and optional descriptions
- List tasks (all or incomplete only)
- Update existing task details
- Delete tasks
- Mark tasks as complete/incomplete

## 🛠 Tech Stack

- **Language**: Python 3.13
- **Package Manager**: UV (ultra-fast Python package installer)
- **Development Environment**: WSL 2 (Windows Subsystem for Linux)
- **CLI Framework**: argparse (Python standard library)
- **Code Standards**: PEP 8

## 📦 Installation

### Prerequisites

- Python 3.13 or higher
- UV package manager
- WSL 2 (for Windows users)

### Setup

1. Clone or navigate to the project directory:
   ```bash
   cd /path/to/todo-cli
   ```

2. Synchronize dependencies with UV:
   ```bash
   uv sync
   ```

3. Verify installation:
   ```bash
   uv run main.py --help
   ```

## 🚀 Usage

### Basic Command Structure

```bash
uv run main.py <command> [arguments] [options]
```

### Available Commands

#### 1. Add a Task

Add a new task with a title and optional description.

```bash
# Add a simple task
uv run main.py add "Buy groceries"

# Add a task with description
uv run main.py add "Buy groceries" --description "Milk, eggs, bread, and coffee"
```

**Output:**
```
Added task: [ ] 1. Buy groceries - Milk, eggs, bread, and coffee
```

#### 2. List Tasks

Display tasks. By default, shows only incomplete tasks.

```bash
# List incomplete tasks only (default)
uv run main.py list

# List all tasks (including completed)
uv run main.py list --all
```

**Output:**
```
[ ] 1. Buy groceries - Milk, eggs, bread, and coffee
[ ] 2. Finish project report
[✓] 3. Call dentist
```

#### 3. Update a Task

Modify the title or description of an existing task.

```bash
# Update title only
uv run main.py update 1 --title "Buy groceries and snacks"

# Update description only
uv run main.py update 1 --description "Milk, eggs, bread, coffee, and cookies"

# Update both title and description
uv run main.py update 1 --title "Weekly shopping" --description "All grocery items"
```

**Output:**
```
Updated task: [ ] 1. Weekly shopping - All grocery items
```

#### 4. Mark Task as Done

Toggle the completion status of a task.

```bash
# Mark task as complete
uv run main.py done 1

# Toggle back to incomplete
uv run main.py done 1
```

**Output:**
```
Task 1 marked as completed
```

#### 5. Delete a Task

Permanently remove a task.

```bash
uv run main.py delete 1
```

**Output:**
```
Deleted task 1
```

## 📝 Complete Workflow Example

```bash
# Add three tasks
uv run main.py add "Buy groceries" --description "Weekly shopping"
uv run main.py add "Finish project report"
uv run main.py add "Call dentist" --description "Schedule annual checkup"

# List all incomplete tasks
uv run main.py list

# Mark one task as complete
uv run main.py done 3

# Update a task
uv run main.py update 1 --title "Buy groceries and meal prep items"

# List all tasks (including completed)
uv run main.py list --all

# Delete a task
uv run main.py delete 2
```

## 🏗 Project Structure

```
.
├── main.py                 # Entry point
├── src/
│   └── todo.py            # Core implementation
├── spec.md                # Current specification
├── specs_history/
│   └── v1_spec.md        # Initial specification draft
├── Constitution.md        # SDD workflow rules
├── CLAUDE.md             # Technical guidelines
└── README.md             # This file
```

## 🎯 Development Philosophy

This project follows **Spec-Driven Development (SDD)**:

1. **Specification First**: Features are defined in `spec.md` before implementation
2. **AI-Assisted Coding**: Claude AI generates code based on specifications
3. **Iterative Refinement**: Specifications evolve through versioned history
4. **Human Oversight**: Developers review and validate AI-generated code

## 🔮 Future Enhancements (Phase 2+)

- Persistent storage (JSON/SQLite)
- Task priorities and due dates
- Categories and tags
- Search and filter capabilities
- Export/import functionality

## 📄 License

This project is part of a Spec-Driven Development Hackathon submission.

## 🤝 Contributing

This is a hackathon project following strict SDD principles:
- All code changes must be preceded by specification updates
- AI (Claude) handles implementation based on specifications
- Human developers manage specifications and validation

## 📞 Support

For issues or questions related to this hackathon submission, please refer to the `spec.md` and `Constitution.md` files for project requirements and constraints.

---

**Built with ❤️ using Spec-Driven Development**
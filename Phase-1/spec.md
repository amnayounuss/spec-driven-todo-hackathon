# Todo CLI Application - Specification v2.0 (Current)

**Version**: 2.0  
**Date**: Phase 1 - Final Implementation  
**Status**: Active

## Project Overview

A command-line todo application implementing Spec-Driven Development (SDD) methodology. This specification defines the complete data model and command interface for Phase 1: In-Memory Implementation.

## Philosophy

This project follows strict Spec-Driven Development principles:
- Specifications are written before code
- AI (Claude) implements code based on specifications
- Human developers manage specifications and validation
- All features must be specified before implementation

## Data Model

### Task Entity

Each task in the system contains the following attributes:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | Integer | Yes | Auto-incrementing unique identifier |
| `title` | String | Yes | Task name/summary |
| `description` | String | No | Detailed task description (default: empty string) |
| `done` | Boolean | Yes | Completion status (default: false) |

### Storage

**Phase 1**: In-memory storage using Python dictionary
- Tasks stored in `dict[int, Task]`
- Data lost on application exit
- Next ID tracked for auto-increment

**Future Phases**: Persistent storage (JSON/SQLite) planned

## Command Interface

All commands follow the pattern:
```
uv run main.py <command> [arguments] [options]
```

### 1. Add Command

**Purpose**: Create a new task

**Syntax**:
```bash
add <title> [--description <text>]
```

**Arguments**:
- `title` (required): Task title as a string
- `--description` (optional): Detailed description

**Behavior**:
- Assigns next available ID
- Sets `done` status to `false`
- Displays confirmation with full task details

**Examples**:
```bash
uv run main.py add "Buy groceries"
uv run main.py add "Buy groceries" --description "Milk, eggs, bread"
```

**Output**:
```
Added task: [ ] 1. Buy groceries - Milk, eggs, bread
```

### 2. List Command

**Purpose**: Display tasks with optional filtering

**Syntax**:
```bash
list [--all]
```

**Options**:
- `--all` (optional): Show all tasks including completed
- Default: Show only incomplete tasks (`done = false`)

**Behavior**:
- Lists tasks with visual status indicator
- Shows ID, title, and description (if present)
- Displays "No tasks found." if list is empty

**Examples**:
```bash
uv run main.py list           # Incomplete only
uv run main.py list --all     # All tasks
```

**Output**:
```
[ ] 1. Buy groceries - Milk, eggs, bread
[✓] 2. Call dentist
[ ] 3. Finish project report
```

### 3. Update Command

**Purpose**: Modify existing task attributes

**Syntax**:
```bash
update <id> [--title <text>] [--description <text>]
```

**Arguments**:
- `id` (required): Task ID to update
- `--title` (optional): New title
- `--description` (optional): New description

**Behavior**:
- At least one optional argument must be provided
- Updates only specified fields
- Preserves `done` status
- Returns error if task ID not found

**Examples**:
```bash
uv run main.py update 1 --title "Buy groceries and snacks"
uv run main.py update 1 --description "Updated shopping list"
uv run main.py update 1 --title "Weekly shopping" --description "All items"
```

**Output**:
```
Updated task: [ ] 1. Weekly shopping - All items
```

**Error Cases**:
```
Error: Task 99 not found
Error: Provide at least --title or --description to update
```

### 4. Delete Command

**Purpose**: Permanently remove a task

**Syntax**:
```bash
delete <id>
```

**Arguments**:
- `id` (required): Task ID to delete

**Behavior**:
- Removes task from storage
- Returns error if task ID not found
- No confirmation prompt (destructive action)

**Examples**:
```bash
uv run main.py delete 1
```

**Output**:
```
Deleted task 1
```

**Error Cases**:
```
Error: Task 99 not found
```

### 5. Done Command

**Purpose**: Toggle task completion status

**Syntax**:
```bash
done <id>
```

**Arguments**:
- `id` (required): Task ID to toggle

**Behavior**:
- Toggles `done` status: `false → true` or `true → false`
- Returns error if task ID not found
- Displays new status after toggle

**Examples**:
```bash
uv run main.py done 1
```

**Output**:
```
Task 1 marked as completed
```
Or if toggling back:
```
Task 1 marked as incomplete
```

**Error Cases**:
```
Error: Task 99 not found
```

## Technical Requirements

### Programming Language
- Python 3.13 or higher
- PEP 8 style compliance
- Type hints for all functions and methods

### Package Management
- UV package manager for dependency management
- Command: `uv sync` for setup
- Command: `uv run main.py <command>` for execution

### Architecture

#### File Structure
```
.
├── main.py              # Entry point
├── src/
│   └── todo.py         # Core implementation
│       ├── Task class
│       ├── TaskManager class
│       └── main() function
├── spec.md             # This file
├── Constitution.md     # SDD rules
└── CLAUDE.md          # Technical guidelines
```

#### Class Design

**Task Class**:
- Attributes: `id`, `title`, `description`, `done`
- Methods: `__init__()`, `__repr__()`

**TaskManager Class**:
- Attributes: `tasks` (dict), `next_id` (int)
- Methods:
  - `add(title, description) -> Task`
  - `list_tasks(show_all) -> list[Task]`
  - `update(id, title, description) -> Optional[Task]`
  - `delete(id) -> bool`
  - `done(id) -> Optional[Task]`

### CLI Framework
- Standard library `argparse`
- Subparsers for each command
- Proper help messages and error handling

### Error Handling

**User Errors**:
- Invalid task ID: Display "Error: Task {id} not found"
- Missing arguments: Display usage help
- Exit with status code 1 on errors

**System Errors**:
- Follow Python conventions
- Allow exceptions to propagate for debugging

## Development Workflow

1. **Specification Phase**: Define or update this specification
2. **Implementation Phase**: AI generates code based on spec
3. **Validation Phase**: Human tests and validates implementation
4. **Iteration Phase**: Update spec if changes needed, repeat

## Testing Checklist

- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] List tasks (default - incomplete only)
- [ ] List all tasks (with --all flag)
- [ ] Update task title
- [ ] Update task description
- [ ] Update both title and description
- [ ] Toggle task to done
- [ ] Toggle task back to incomplete
- [ ] Delete task
- [ ] Error handling for invalid IDs
- [ ] Error handling for missing arguments

## Future Enhancements (Out of Scope for Phase 1)

### Phase 2: Persistence
- JSON file storage
- Load tasks on startup
- Save tasks on modification

### Phase 3: Advanced Features
- Priority levels (high/medium/low)
- Due dates and reminders
- Categories/tags
- Search and filter
- Sort by various criteria

### Phase 4: Multi-User
- User authentication
- Shared tasks
- Task assignment

## Compliance Requirements

### Hackathon Requirements
- ✅ Complete specification before coding
- ✅ AI-only implementation (no manual coding)
- ✅ Specification versioning (specs_history/)
- ✅ Clear documentation (README.md)
- ✅ Professional code quality

### Code Standards
- ✅ PEP 8 compliance
- ✅ Type hints throughout
- ✅ Comprehensive docstrings
- ✅ Consistent naming conventions
- ✅ Error handling

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Initial | Basic CRUD without descriptions or updates |
| 2.0 | Current | Added descriptions, update command, list filtering |

---

**Specification Status**: Complete and Implemented  
**Next Review**: After Phase 1 validation and testing
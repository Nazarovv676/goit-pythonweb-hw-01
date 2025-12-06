# Python SOLID & Factory Pattern Implementation

This project demonstrates two key software engineering patterns:

1. **Factory Pattern** - Vehicle creation with regional specifications (US/EU)
2. **SOLID Principles** - Refactored library management system

## Requirements

- Python ≥3.11
- Poetry (for dependency management)

## Setup

### Option 1: Using Poetry (Recommended)

Poetry automatically manages virtual environments and dependencies. **No need to manually create a venv directory** - Poetry handles this for you:

```bash
# Install Poetry if you don't have it
# See: https://python-poetry.org/docs/#installation
curl -sSL https://install.python-poetry.org | python3 -

# Install dependencies (creates virtual environment automatically)
poetry install

# Option 1: Run commands directly (recommended - no activation needed)
poetry run pytest -v
poetry run python -m task1_factory.main
poetry run python -m task2_solid.cli

# Option 2: Activate the virtual environment manually
# Get the path and activate it:
source $(poetry env info --path)/bin/activate

# Option 3: Install shell plugin for old 'poetry shell' command
poetry self add poetry-plugin-shell
# Then use: poetry shell
```

**Note:** 
- Poetry stores its virtual environments in `~/.cache/pypoetry/virtualenvs/` by default, not in the project directory.
- In Poetry 2.x, `poetry shell` is not available by default. The recommended approach is to use `poetry run` for commands.
- To manually activate, use: `source $(poetry env info --path)/bin/activate`

### Option 2: Using Standard Virtual Environment

If you prefer not to use Poetry:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install pytest
```

## Project Structure

```
.
├── task1_factory/          # Factory pattern implementation
│   ├── vehicles.py         # Vehicle base classes and implementations
│   ├── factories.py        # Factory classes (US/EU)
│   ├── main.py            # Demo script
│   └── tests/
│       └── test_factory.py
├── task2_solid/           # SOLID principles implementation
│   ├── domain.py          # Book entity
│   ├── interfaces.py      # LibraryInterface (ISP)
│   ├── library.py         # Library implementations (LSP)
│   ├── manager.py         # LibraryManager (DIP)
│   ├── cli.py             # Command-line interface
│   └── tests/
│       └── test_solid.py
├── pyproject.toml         # Poetry & tool configuration
├── poetry.lock            # Poetry lock file (generated)
└── README.md
```

## Running the Tasks

### Task 1: Factory Pattern

Run the demo:

```bash
python -m task1_factory.main
```

Run tests:

```bash
pytest task1_factory/tests/ -v
```

### Task 2: SOLID Library System

Run the CLI application:

```bash
python -m task2_solid.cli
```

Available commands:
- `add` - Add a new book (prompts for title, author, year)
- `remove` - Remove a book by title
- `show` - List all books
- `exit` - Exit the application

Run tests:

```bash
pytest task2_solid/tests/ -v
```

## Running All Tests

```bash
# With Poetry
poetry run pytest -v

# Without Poetry (if using venv)
pytest -v
```

## Poetry Commands Reference

Common Poetry commands for dependency management:

```bash
# Install dependencies (creates venv if needed)
poetry install

# Run commands (recommended - no activation needed)
poetry run pytest -v
poetry run python -m task1_factory.main

# Manually activate virtual environment
source $(poetry env info --path)/bin/activate

# Or install shell plugin for old 'poetry shell' command
poetry self add poetry-plugin-shell

# Add a new dependency
poetry add package-name

# Add a development dependency
poetry add --group dev package-name

# Remove a dependency
poetry remove package-name

# Update dependencies
poetry update

# Show dependency tree
poetry show --tree

# Export requirements.txt (if needed)
poetry export -f requirements.txt --output requirements.txt --without-hashes
```

**Note:** The `poetry.lock` file will be automatically generated when you run `poetry install`. This file should be committed to version control to ensure reproducible builds across different environments.

## Code Quality

- Full type hints throughout
- Black-formatted code (PEP8 compliant)
- Logging at INFO level (no prints in domain code)
- Comprehensive test coverage
- SOLID principles demonstrated:
  - **SRP**: Book entity, separate concerns
  - **OCP**: LoggingLibrary extends without modification
  - **LSP**: ReadOnlyLibrary can substitute LibraryInterface
  - **ISP**: Minimal LibraryInterface
  - **DIP**: Manager depends on abstraction


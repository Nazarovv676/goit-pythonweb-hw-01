# Python SOLID & Factory Pattern Implementation

This project demonstrates two key software engineering patterns:

1. **Factory Pattern** - Vehicle creation with regional specifications (US/EU)
2. **SOLID Principles** - Refactored library management system

## Requirements

- Python ≥3.11
- pytest (for running tests)

## Setup

### Virtual Environment (Recommended)

Create and activate a virtual environment:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### Installation

Install the required dependencies:

```bash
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
├── pyproject.toml         # Project configuration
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
pytest -v
```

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


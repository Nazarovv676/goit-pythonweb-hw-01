# task2_solid/cli.py
"""Command-line interface for the library system."""

import logging

from task2_solid.library import InMemoryLibrary
from task2_solid.manager import LibraryManager

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(name)s - %(message)s",
)

logger = logging.getLogger(__name__)


def main() -> None:
    """Run the library CLI application."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    print("Library Management System")
    print("Commands: add, remove, show, exit")
    print("-" * 40)

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "exit":
            print("Goodbye!")
            break
        elif command == "add":
            title = input("Enter title: ").strip()
            author = input("Enter author: ").strip()
            year_input = input("Enter year: ").strip()

            if not title or not author:
                print("Error: Title and author are required")
                continue

            if manager.add_book(title, author, year_input):
                print(f"Book '{title}' added successfully")
            else:
                print(f"Error: Invalid year '{year_input}'")
        elif command == "remove":
            title = input("Enter title to remove: ").strip()

            if not title:
                print("Error: Title is required")
                continue

            if manager.remove_book(title):
                print(f"Book '{title}' removed successfully")
            else:
                print(f"Book '{title}' not found")
        elif command == "show":
            books = manager.list_books()
            if not books:
                print("No books in the library")
            else:
                print("\nBooks in library:")
                for book in books:
                    print(f"  - {book.title} by {book.author} ({book.year})")
        else:
            print(f"Unknown command: {command}")
            print("Available commands: add, remove, show, exit")


if __name__ == "__main__":
    main()


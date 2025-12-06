# task2_solid/manager.py
"""Library manager coordinating application logic and validation."""

import logging
from typing import Optional

from task2_solid.domain import Book
from task2_solid.interfaces import LibraryInterface

logger = logging.getLogger(__name__)


class LibraryManager:
    """
    Manager for library operations with validation.

    Follows Dependency Inversion Principle - depends on
    LibraryInterface abstraction, not concrete implementations.
    """

    def __init__(self, library: LibraryInterface) -> None:
        """
        Initialize the library manager.

        Args:
            library: The library implementation to use
        """
        self._library = library

    def add_book(self, title: str, author: str, year: str | int) -> bool:
        """
        Add a book to the library with validation.

        Args:
            title: The title of the book
            author: The author of the book
            year: The publication year (will be converted to int)

        Returns:
            True if the book was added successfully, False otherwise
        """
        try:
            year_int = int(year)
        except (ValueError, TypeError) as e:
            logger.warning(f"Invalid year '{year}': {e}")
            return False

        book = Book(title=title, author=author, year=year_int)
        self._library.add_book(book)
        logger.info(f"Manager: Successfully added book '{title}'")
        return True

    def remove_book(self, title: str) -> bool:
        """
        Remove a book from the library.

        Args:
            title: The title of the book to remove

        Returns:
            True if the book was removed, False if not found
        """
        result = self._library.remove_book(title)
        if result:
            logger.info(f"Manager: Successfully removed book '{title}'")
        else:
            logger.info(f"Manager: Failed to remove book '{title}' (not found)")
        return result

    def list_books(self) -> list[Book]:
        """
        List all books in the library.

        Returns:
            A list of all books in the library
        """
        books = self._library.list_books()
        logger.info(f"Manager: Retrieved {len(books)} book(s)")
        return books


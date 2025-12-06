# task2_solid/library.py
"""Library implementations following SOLID principles."""

import logging
from typing import Optional

from task2_solid.domain import Book
from task2_solid.interfaces import LibraryInterface

logger = logging.getLogger(__name__)


class InMemoryLibrary(LibraryInterface):
    """
    In-memory implementation of LibraryInterface.

    Follows Liskov Substitution Principle - can be used
    anywhere LibraryInterface is expected.
    """

    def __init__(self) -> None:
        """Initialize an empty in-memory library."""
        self._books: list[Book] = []

    def add_book(self, book: Book) -> None:
        """
        Add a book to the library.

        Args:
            book: The book to add
        """
        self._books.append(book)
        logger.info(f"Added book: {book.title} by {book.author} ({book.year})")

    def remove_book(self, title: str) -> bool:
        """
        Remove a book from the library by title.

        Args:
            title: The title of the book to remove

        Returns:
            True if the book was removed, False if not found
        """
        for i, book in enumerate(self._books):
            if book.title == title:
                removed = self._books.pop(i)
                logger.info(f"Removed book: {removed.title} by {removed.author}")
                return True
        logger.info(f"Book not found for removal: {title}")
        return False

    def list_books(self) -> list[Book]:
        """
        List all books in the library.

        Returns:
            A list of all books in the library
        """
        logger.info(f"Listing {len(self._books)} book(s)")
        return self._books.copy()


class ReadOnlyLibrary(LibraryInterface):
    """
    Read-only wrapper around a LibraryInterface.

    Demonstrates Liskov Substitution Principle - can replace
    LibraryInterface in read-only contexts.
    """

    def __init__(self, library: LibraryInterface) -> None:
        """
        Initialize a read-only library wrapper.

        Args:
            library: The underlying library to wrap
        """
        self._library = library

    def add_book(self, book: Book) -> None:
        """
        Attempt to add a book (raises error in read-only mode).

        Args:
            book: The book to add

        Raises:
            RuntimeError: Always, as this is a read-only library
        """
        raise RuntimeError("Cannot add books to read-only library")

    def remove_book(self, title: str) -> bool:
        """
        Attempt to remove a book (raises error in read-only mode).

        Args:
            title: The title of the book to remove

        Raises:
            RuntimeError: Always, as this is a read-only library
        """
        raise RuntimeError("Cannot remove books from read-only library")

    def list_books(self) -> list[Book]:
        """
        List all books in the library.

        Returns:
            A list of all books in the library
        """
        return self._library.list_books()


class LoggingLibrary(LibraryInterface):
    """
    Decorator that adds logging to library operations.

    Demonstrates Open/Closed Principle - extends behavior
    without modifying the underlying library implementation.
    """

    def __init__(self, library: LibraryInterface) -> None:
        """
        Initialize a logging wrapper around a library.

        Args:
            library: The underlying library to wrap
        """
        self._library = library

    def add_book(self, book: Book) -> None:
        """
        Add a book with additional logging.

        Args:
            book: The book to add
        """
        logger.info(f"LoggingLibrary: About to add book '{book.title}'")
        self._library.add_book(book)
        logger.info(f"LoggingLibrary: Successfully added book '{book.title}'")

    def remove_book(self, title: str) -> bool:
        """
        Remove a book with additional logging.

        Args:
            title: The title of the book to remove

        Returns:
            True if the book was removed, False if not found
        """
        logger.info(f"LoggingLibrary: About to remove book '{title}'")
        result = self._library.remove_book(title)
        logger.info(f"LoggingLibrary: Removal result for '{title}': {result}")
        return result

    def list_books(self) -> list[Book]:
        """
        List all books with additional logging.

        Returns:
            A list of all books in the library
        """
        logger.info("LoggingLibrary: Listing books")
        books = self._library.list_books()
        logger.info(f"LoggingLibrary: Found {len(books)} book(s)")
        return books


# task2_solid/interfaces.py
"""Interface definitions following Interface Segregation Principle."""

from abc import ABC, abstractmethod

from task2_solid.domain import Book


class LibraryInterface(ABC):
    """
    Interface for library operations.

    Follows Interface Segregation Principle by exposing only
    the operations needed by higher layers.
    """

    @abstractmethod
    def add_book(self, book: Book) -> None:
        """
        Add a book to the library.

        Args:
            book: The book to add
        """
        pass

    @abstractmethod
    def remove_book(self, title: str) -> bool:
        """
        Remove a book from the library by title.

        Args:
            title: The title of the book to remove

        Returns:
            True if the book was removed, False if not found
        """
        pass

    @abstractmethod
    def list_books(self) -> list[Book]:
        """
        List all books in the library.

        Returns:
            A list of all books in the library
        """
        pass


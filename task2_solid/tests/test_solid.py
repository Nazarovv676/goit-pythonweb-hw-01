# task2_solid/tests/test_solid.py
"""Tests for SOLID principles implementation."""

import logging

import pytest

from task2_solid.domain import Book
from task2_solid.interfaces import LibraryInterface
from task2_solid.library import InMemoryLibrary, LoggingLibrary, ReadOnlyLibrary
from task2_solid.manager import LibraryManager


def test_library_manager_works_with_any_interface() -> None:
    """Test that LibraryManager works with any LibraryInterface (LSP/DIP)."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    assert manager.add_book("Test Book", "Test Author", 2023)
    books = manager.list_books()
    assert len(books) == 1
    assert books[0].title == "Test Book"


def test_add_book_valid() -> None:
    """Test adding a valid book."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    result = manager.add_book("1984", "George Orwell", 1949)
    assert result is True

    books = manager.list_books()
    assert len(books) == 1
    assert books[0].title == "1984"
    assert books[0].author == "George Orwell"
    assert books[0].year == 1949


def test_add_book_invalid_year() -> None:
    """Test adding a book with invalid year."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    result = manager.add_book("Test", "Author", "not-a-year")
    assert result is False

    books = manager.list_books()
    assert len(books) == 0


def test_add_book_year_as_string() -> None:
    """Test adding a book with year as string (should be converted)."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    result = manager.add_book("Test", "Author", "2020")
    assert result is True

    books = manager.list_books()
    assert len(books) == 1
    assert books[0].year == 2020


def test_remove_book_exists() -> None:
    """Test removing an existing book."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    manager.add_book("Test Book", "Author", 2023)
    result = manager.remove_book("Test Book")

    assert result is True
    books = manager.list_books()
    assert len(books) == 0


def test_remove_book_not_exists() -> None:
    """Test removing a non-existent book."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    result = manager.remove_book("Non-existent")
    assert result is False


def test_list_books_empty() -> None:
    """Test listing books from empty library."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    books = manager.list_books()
    assert books == []


def test_list_books_multiple() -> None:
    """Test listing multiple books."""
    library = InMemoryLibrary()
    manager = LibraryManager(library)

    manager.add_book("Book 1", "Author 1", 2020)
    manager.add_book("Book 2", "Author 2", 2021)
    manager.add_book("Book 3", "Author 3", 2022)

    books = manager.list_books()
    assert len(books) == 3
    titles = {book.title for book in books}
    assert titles == {"Book 1", "Book 2", "Book 3"}


def test_logging_library_extends_behavior(caplog: pytest.LogCaptureFixture) -> None:
    """Test that LoggingLibrary extends behavior without modifying InMemoryLibrary (OCP)."""
    with caplog.at_level(logging.INFO):
        base_library = InMemoryLibrary()
        logging_library = LoggingLibrary(base_library)
        manager = LibraryManager(logging_library)

        manager.add_book("Test Book", "Author", 2023)
        manager.list_books()

    # Check that both base and logging messages appear
    assert "Added book: Test Book" in caplog.text
    assert "LoggingLibrary: About to add book" in caplog.text
    assert "LoggingLibrary: Successfully added book" in caplog.text
    assert "LoggingLibrary: Listing books" in caplog.text


def test_readonly_library_can_list() -> None:
    """Test that ReadOnlyLibrary can list books (LSP)."""
    base_library = InMemoryLibrary()
    base_library.add_book(Book("Test", "Author", 2023))

    readonly_library = ReadOnlyLibrary(base_library)
    manager = LibraryManager(readonly_library)

    books = manager.list_books()
    assert len(books) == 1
    assert books[0].title == "Test"


def test_readonly_library_cannot_add() -> None:
    """Test that ReadOnlyLibrary raises error on add."""
    base_library = InMemoryLibrary()
    readonly_library = ReadOnlyLibrary(base_library)
    manager = LibraryManager(readonly_library)

    with pytest.raises(RuntimeError, match="Cannot add books"):
        manager.add_book("Test", "Author", 2023)


def test_readonly_library_cannot_remove() -> None:
    """Test that ReadOnlyLibrary raises error on remove."""
    base_library = InMemoryLibrary()
    base_library.add_book(Book("Test", "Author", 2023))

    readonly_library = ReadOnlyLibrary(base_library)
    manager = LibraryManager(readonly_library)

    with pytest.raises(RuntimeError, match="Cannot remove books"):
        manager.remove_book("Test")


def test_inmemory_library_logs_operations(caplog: pytest.LogCaptureFixture) -> None:
    """Test that InMemoryLibrary logs operations at INFO level."""
    with caplog.at_level(logging.INFO):
        library = InMemoryLibrary()
        book = Book("Test Book", "Test Author", 2023)

        library.add_book(book)
        library.list_books()
        library.remove_book("Test Book")
        library.remove_book("Non-existent")

    assert "Added book: Test Book" in caplog.text
    assert "Listing 1 book(s)" in caplog.text
    assert "Removed book: Test Book" in caplog.text
    assert "Book not found for removal: Non-existent" in caplog.text


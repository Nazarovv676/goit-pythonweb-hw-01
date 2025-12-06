# task2_solid/domain.py
"""Domain entities for the library system."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    """
    A book entity representing a book in the library.

    Attributes:
        title: The title of the book
        author: The author of the book
        year: The publication year of the book
    """

    title: str
    author: str
    year: int


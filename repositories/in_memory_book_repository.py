from typing import Optional
from interfaces.book_repository import IBookRepository
from models.book import Book


class InMemoryBookRepository(IBookRepository):
    """Implementación en memoria del repositorio de libros."""
    
    def __init__(self):
        self._books: dict[str, Book] = {}
    
    def add(self, book: Book) -> None:
        if book.id in self._books:
            raise ValueError(f"El libro con ID '{book.id}' ya existe")
        self._books[book.id] = book
    
    def get_by_id(self, book_id: str) -> Optional[Book]:
        return self._books.get(book_id)
    
    def get_all(self) -> list[Book]:
        return list(self._books.values())
    
    def update(self, book: Book) -> None:
        if book.id not in self._books:
            raise ValueError(f"El libro con ID '{book.id}' no existe")
        self._books[book.id] = book
    
    def delete(self, book_id: str) -> None:
        if book_id in self._books:
            del self._books[book_id]
    
    def get_available_books(self) -> list[Book]:
        return [book for book in self._books.values() if book.is_available()]

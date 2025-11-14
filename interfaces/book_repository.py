from abc import ABC, abstractmethod
from typing import Optional
from models.book import Book


class IBookRepository(ABC):
    """Interfaz para repositorio de libros."""
    
    @abstractmethod
    def add(self, book: Book) -> None:
        pass
    
    @abstractmethod
    def get_by_id(self, book_id: str) -> Optional[Book]:
        pass
    
    @abstractmethod
    def get_all(self) -> list[Book]:
        pass
    
    @abstractmethod
    def update(self, book: Book) -> None:
        pass
    
    @abstractmethod
    def delete(self, book_id: str) -> None:
        pass
    
    @abstractmethod
    def get_available_books(self) -> list[Book]:
        pass
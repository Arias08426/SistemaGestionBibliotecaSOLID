from dataclasses import dataclass
from enum import Enum


class BookStatus(Enum):
    AVAILABLE = "disponible"
    BORROWED = "prestado"


@dataclass
class Book:
    """Representa un libro en la biblioteca."""
    id: str
    title: str
    author: str
    isbn: str
    status: BookStatus = BookStatus.AVAILABLE
    
    def is_available(self) -> bool:
        return self.status == BookStatus.AVAILABLE
    
    def borrow(self) -> None:
        if not self.is_available():
            raise ValueError(f"El libro '{self.title}' no está disponible")
        self.status = BookStatus.BORROWED
    
    def return_book(self) -> None:
        if self.is_available():
            raise ValueError(f"El libro '{self.title}' no estaba prestado")
        self.status = BookStatus.AVAILABLE
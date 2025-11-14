from dataclasses import dataclass, field


@dataclass
class User:
    """Representa un usuario de la biblioteca."""
    id: str
    name: str
    email: str
    phone: str
    borrowed_books: list[str] = field(default_factory=list)
    
    def can_borrow(self, max_books: int = 3) -> bool:
        return len(self.borrowed_books) < max_books
    
    def add_borrowed_book(self, book_id: str) -> None:
        if book_id not in self.borrowed_books:
            self.borrowed_books.append(book_id)
    
    def remove_borrowed_book(self, book_id: str) -> None:
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
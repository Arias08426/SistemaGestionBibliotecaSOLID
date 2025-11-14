from interfaces.book_repository import IBookRepository
from interfaces.user_repository import IUserRepository
from interfaces.loan_repository import ILoanRepository
from models.book import Book
from models.user import User
from models.loan import Loan


class LibraryService:
    """Servicio para operaciones generales de la biblioteca."""
    
    def __init__(
        self,
        book_repository: IBookRepository,
        user_repository: IUserRepository,
        loan_repository: ILoanRepository
    ):
        self._book_repo = book_repository
        self._user_repo = user_repository
        self._loan_repo = loan_repository
    
    def register_book(
        self, book_id: str, title: str, author: str, isbn: str
    ) -> Book:
        """Registra un nuevo libro en la biblioteca."""
        book = Book(id=book_id, title=title, author=author, isbn=isbn)
        self._book_repo.add(book)
        return book
    
    def register_user(
        self, user_id: str, name: str, email: str, phone: str
    ) -> User:
        """Registra un nuevo usuario en la biblioteca."""
        user = User(id=user_id, name=name, email=email, phone=phone)
        self._user_repo.add(user)
        return user
    
    def get_all_books(self) -> list[Book]:
        """Obtiene todos los libros de la biblioteca."""
        return self._book_repo.get_all()
    
    def get_available_books(self) -> list[Book]:
        """Obtiene todos los libros disponibles."""
        return self._book_repo.get_available_books()
    
    def get_user_loan_history(self, user_id: str) -> list[Loan]:
        """Obtiene el historial de préstamos de un usuario."""
        return self._loan_repo.get_loans_by_user(user_id)
    
    def get_user_active_loans(self, user_id: str) -> list[Loan]:
        """Obtiene los préstamos activos de un usuario."""
        return self._loan_repo.get_active_loans_by_user(user_id)
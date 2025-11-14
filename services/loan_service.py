from datetime import datetime
from interfaces.book_repository import IBookRepository
from interfaces.user_repository import IUserRepository
from interfaces.loan_repository import ILoanRepository
from models.book import Book
from models.user import User
from models.loan import Loan


class LoanService:
    """Servicio para gestionar préstamos y devoluciones."""
    
    def __init__(
        self,
        book_repository: IBookRepository,
        user_repository: IUserRepository,
        loan_repository: ILoanRepository
    ):
        self._book_repo = book_repository
        self._user_repo = user_repository
        self._loan_repo = loan_repository
    
    def borrow_book(self, user_id: str, book_id: str) -> Loan:
        """Procesa el préstamo de un libro a un usuario."""
        user = self._validate_user(user_id)
        book = self._validate_book(book_id)
        
        self._check_user_can_borrow(user)
        self._check_book_is_available(book)
        
        loan = self._create_loan(user_id, book_id)
        self._update_book_status(book, borrowed=True)
        self._update_user_borrowed_books(user, book_id, add=True)
        
        return loan
    
    def return_book(self, book_id: str) -> Loan:
        """Procesa la devolución de un libro."""
        book = self._validate_book(book_id)
        loan = self._validate_active_loan(book_id)
        user = self._validate_user(loan.user_id)
        
        self._complete_loan(loan)
        self._update_book_status(book, borrowed=False)
        self._update_user_borrowed_books(user, book_id, add=False)
        
        return loan
    
    def _validate_user(self, user_id: str) -> User:
        user = self._user_repo.get_by_id(user_id)
        if not user:
            raise ValueError(f"Usuario con ID '{user_id}' no encontrado")
        return user
    
    def _validate_book(self, book_id: str) -> Book:
        book = self._book_repo.get_by_id(book_id)
        if not book:
            raise ValueError(f"Libro con ID '{book_id}' no encontrado")
        return book
    
    def _validate_active_loan(self, book_id: str) -> Loan:
        loan = self._loan_repo.get_active_loan_by_book(book_id)
        if not loan:
            raise ValueError(f"No hay préstamo activo para el libro '{book_id}'")
        return loan
    
    def _check_user_can_borrow(self, user: User) -> None:
        if not user.can_borrow():
            raise ValueError(
                f"El usuario '{user.name}' ha alcanzado el límite de préstamos"
            )
    
    def _check_book_is_available(self, book: Book) -> None:
        if not book.is_available():
            raise ValueError(f"El libro '{book.title}' no está disponible")
    
    def _create_loan(self, user_id: str, book_id: str) -> Loan:
        loan_id = f"loan_{user_id}_{book_id}_{datetime.now().timestamp()}"
        loan = Loan(
            id=loan_id,
            user_id=user_id,
            book_id=book_id,
            loan_date=datetime.now()
        )
        self._loan_repo.add(loan)
        return loan
    
    def _complete_loan(self, loan: Loan) -> None:
        loan.complete_return()
        self._loan_repo.update(loan)
    
    def _update_book_status(self, book: Book, borrowed: bool) -> None:
        if borrowed:
            book.borrow()
        else:
            book.return_book()
        self._book_repo.update(book)
    
    def _update_user_borrowed_books(
        self, user: User, book_id: str, add: bool
    ) -> None:
        if add:
            user.add_borrowed_book(book_id)
        else:
            user.remove_borrowed_book(book_id)
        self._user_repo.update(user)
from abc import ABC, abstractmethod
from typing import Optional
from models.loan import Loan


class ILoanRepository(ABC):
    """Interfaz para repositorio de préstamos."""
    
    @abstractmethod
    def add(self, loan: Loan) -> None:
        pass
    
    @abstractmethod
    def get_by_id(self, loan_id: str) -> Optional[Loan]:
        pass
    
    @abstractmethod
    def get_all(self) -> list[Loan]:
        pass
    
    @abstractmethod
    def get_active_loans_by_user(self, user_id: str) -> list[Loan]:
        pass
    
    @abstractmethod
    def get_loans_by_user(self, user_id: str) -> list[Loan]:
        pass
    
    @abstractmethod
    def get_active_loan_by_book(self, book_id: str) -> Optional[Loan]:
        pass
    
    @abstractmethod
    def update(self, loan: Loan) -> None:
        pass
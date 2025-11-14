from typing import Optional
from interfaces.loan_repository import ILoanRepository
from models.loan import Loan


class InMemoryLoanRepository(ILoanRepository):
    """Implementación en memoria del repositorio de préstamos."""
    
    def __init__(self):
        self._loans: dict[str, Loan] = {}
    
    def add(self, loan: Loan) -> None:
        if loan.id in self._loans:
            raise ValueError(f"El préstamo con ID '{loan.id}' ya existe")
        self._loans[loan.id] = loan
    
    def get_by_id(self, loan_id: str) -> Optional[Loan]:
        return self._loans.get(loan_id)
    
    def get_all(self) -> list[Loan]:
        return list(self._loans.values())
    
    def get_active_loans_by_user(self, user_id: str) -> list[Loan]:
        return [
            loan for loan in self._loans.values()
            if loan.user_id == user_id and loan.is_active()
        ]
    
    def get_loans_by_user(self, user_id: str) -> list[Loan]:
        return [
            loan for loan in self._loans.values()
            if loan.user_id == user_id
        ]
    
    def get_active_loan_by_book(self, book_id: str) -> Optional[Loan]:
        for loan in self._loans.values():
            if loan.book_id == book_id and loan.is_active():
                return loan
        return None
    
    def update(self, loan: Loan) -> None:
        if loan.id not in self._loans:
            raise ValueError(f"El préstamo con ID '{loan.id}' no existe")
        self._loans[loan.id] = loan
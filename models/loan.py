from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Loan:
    """Representa una transacción de préstamo."""
    id: str
    user_id: str
    book_id: str
    loan_date: datetime
    return_date: Optional[datetime] = None
    
    def is_active(self) -> bool:
        return self.return_date is None
    
    def complete_return(self) -> None:
        if not self.is_active():
            raise ValueError("Este préstamo ya fue devuelto")
        self.return_date = datetime.now()
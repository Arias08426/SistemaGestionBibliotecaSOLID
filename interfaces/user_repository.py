from abc import ABC, abstractmethod
from typing import Optional
from models.user import User


class IUserRepository(ABC):
    """Interfaz para repositorio de usuarios."""
    
    @abstractmethod
    def add(self, user: User) -> None:
        pass
    
    @abstractmethod
    def get_by_id(self, user_id: str) -> Optional[User]:
        pass
    
    @abstractmethod
    def get_all(self) -> list[User]:
        pass
    
    @abstractmethod
    def update(self, user: User) -> None:
        pass
    
    @abstractmethod
    def delete(self, user_id: str) -> None:
        pass
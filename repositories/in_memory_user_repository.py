from typing import Optional
from interfaces.user_repository import IUserRepository
from models.user import User


class InMemoryUserRepository(IUserRepository):
    """Implementación en memoria del repositorio de usuarios."""
    
    def __init__(self):
        self._users: dict[str, User] = {}
    
    def add(self, user: User) -> None:
        if user.id in self._users:
            raise ValueError(f"El usuario con ID '{user.id}' ya existe")
        self._users[user.id] = user
    
    def get_by_id(self, user_id: str) -> Optional[User]:
        return self._users.get(user_id)
    
    def get_all(self) -> list[User]:
        return list(self._users.values())
    
    def update(self, user: User) -> None:
        if user.id not in self._users:
            raise ValueError(f"El usuario con ID '{user.id}' no existe")
        self._users[user.id] = user
    
    def delete(self, user_id: str) -> None:
        if user_id in self._users:
            del self._users[user_id]
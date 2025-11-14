from models import Book
from models import Loan
from repositories import (
    InMemoryBookRepository,
    InMemoryUserRepository,
    InMemoryLoanRepository
)
from services import LoanService, LibraryService


def print_separator(title: str = "") -> None:
    """Imprime un separador visual."""
    print("\n" + "="*60)
    if title:
        print(f"  {title}")
        print("="*60)


def display_books(books: list[Book], title: str) -> None:
    """Muestra una lista de libros."""
    print_separator(title)
    if not books:
        print("  No hay libros para mostrar")
        return
    
    for book in books:
        print(f"  [{book.id}] {book.title} - {book.author}")
        print(f"      ISBN: {book.isbn} | Estado: {book.status.value}")


def display_loans(loans: list[Loan], title: str) -> None:
    """Muestra una lista de préstamos."""
    print_separator(title)
    if not loans:
        print("  No hay préstamos para mostrar")
        return
    
    for loan in loans:
        status = "Activo" if loan.is_active() else "Devuelto"
        print(f"  Préstamo: {loan.id}")
        print(f"      Libro: {loan.book_id} | Usuario: {loan.user_id}")
        print(f"      Fecha préstamo: {loan.loan_date.strftime('%Y-%m-%d %H:%M')}")
        if loan.return_date:
            print(f"      Fecha devolución: {loan.return_date.strftime('%Y-%m-%d %H:%M')}")
        print(f"      Estado: {status}")


def main():
    """Función principal de demostración."""
    print_separator("SISTEMA DE GESTIÓN DE BIBLIOTECA")
    print("  Aplicando principios SOLID y Clean Code")
    
    # Inicializar repositorios
    book_repo = InMemoryBookRepository()
    user_repo = InMemoryUserRepository()
    loan_repo = InMemoryLoanRepository()
    
    # Inicializar servicios
    library_service = LibraryService(book_repo, user_repo, loan_repo)
    loan_service = LoanService(book_repo, user_repo, loan_repo)
    
    # Registrar libros
    print_separator("Registrando libros en el sistema")
    books_data = [
        ("B001", "Clean Code", "Robert C. Martin", "978-0132350884"),
        ("B002", "Design Patterns", "Gang of Four", "978-0201633610"),
        ("B003", "The Pragmatic Programmer", "Hunt & Thomas", "978-0135957059"),
        ("B004", "Refactoring", "Martin Fowler", "978-0134757599"),
        ("B005", "Domain-Driven Design", "Eric Evans", "978-0321125217"),
    ]
    
    for book_id, title, author, isbn in books_data:
        book = library_service.register_book(book_id, title, author, isbn)
        print(f"  ✓ Registrado: {book.title}")
    
    # Registrar usuarios
    print_separator("Registrando usuarios en el sistema")
    users_data = [
        ("U001", "Ana García", "ana@email.com", "555-0001"),
        ("U002", "Carlos López", "carlos@email.com", "555-0002"),
        ("U003", "María Rodríguez", "maria@email.com", "555-0003"),
    ]
    
    for user_id, name, email, phone in users_data:
        user = library_service.register_user(user_id, name, email, phone)
        print(f"  ✓ Registrado: {user.name}")
    
    # Mostrar todos los libros
    all_books = library_service.get_all_books()
    display_books(all_books, "CATÁLOGO COMPLETO DE LIBROS")
    
    # Realizar préstamos
    print_separator("Procesando préstamos")
    try:
        loan1 = loan_service.borrow_book("U001", "B001")
        print(f"  ✓ Ana García tomó prestado 'Clean Code'")
        
        loan2 = loan_service.borrow_book("U001", "B002")
        print(f"  ✓ Ana García tomó prestado 'Design Patterns'")
        
        loan3 = loan_service.borrow_book("U002", "B003")
        print(f"  ✓ Carlos López tomó prestado 'The Pragmatic Programmer'")
        
        loan4 = loan_service.borrow_book("U003", "B004")
        print(f"  ✓ María Rodríguez tomó prestado 'Refactoring'")
        
    except ValueError as e:
        print(f"  ✗ Error: {e}")
    
    # Mostrar libros disponibles
    available_books = library_service.get_available_books()
    display_books(available_books, "LIBROS DISPONIBLES")
    
    # Mostrar préstamos activos de un usuario
    user_loans = library_service.get_user_active_loans("U001")
    display_loans(user_loans, "PRÉSTAMOS ACTIVOS DE ANA GARCÍA")
    
    # Intentar préstamo que excede el límite
    print_separator("Intentando exceder límite de préstamos")
    try:
        loan_service.borrow_book("U001", "B005")
    except ValueError as e:
        print(f"  ✗ Error esperado: {e}")
    
    # Devolver un libro
    print_separator("Procesando devoluciones")
    try:
        returned_loan = loan_service.return_book("B001")
        print(f"  ✓ 'Clean Code' devuelto exitosamente")
    except ValueError as e:
        print(f"  ✗ Error: {e}")
    
    # Mostrar libros disponibles después de devolución
    available_books = library_service.get_available_books()
    display_books(available_books, "LIBROS DISPONIBLES (DESPUÉS DE DEVOLUCIÓN)")
    
    # Nuevo préstamo después de devolución
    print_separator("Nuevo préstamo después de devolución")
    try:
        loan_service.borrow_book("U003", "B001")
        print(f"  ✓ María Rodríguez tomó prestado 'Clean Code'")
    except ValueError as e:
        print(f"  ✗ Error: {e}")
    
    # Historial completo de préstamos de un usuario
    history = library_service.get_user_loan_history("U001")
    display_loans(history, "HISTORIAL COMPLETO DE PRÉSTAMOS - ANA GARCÍA")
    
    print_separator("Sistema finalizado exitosamente")
    print()


if __name__ == "__main__":
    main()
Sistema de Gestión de Biblioteca  

Una biblioteca necesita un sistema de gestión para administrar su colección de libros, los usuarios que toman prestados los libros y el proceso de préstamo y devolución de libros. El sistema debe ser capaz de manejar múltiples usuarios, libros y transacciones de préstamo/devolución, generar una solución y aplicar los principios SOLID


Arquitectura y organización del proyecto

El proyecto está estructurado utilizando buenas prácticas y separación de responsabilidades:

SistemaGestionBibliotecaSOLID/
│── main.py
│── README.md
│
├── models/
│ ├── init.py
│ ├── book.py
│ ├── user.py
│ ├── loan.py
│
├── interfaces/
│ ├── init.py
│ ├── book_repository_interface.py
│ ├── user_repository_interface.py
│ ├── loan_repository_interface.py
│
├── repositories/
│ ├── init.py
│ ├── in_memory_book_repository.py
│ ├── in_memory_user_repository.py
│ ├── in_memory_loan_repository.py
│
└── services/
├── init.py
├── library_service.py
├── loan_service.py



 Principios SOLID aplicados

 S — Single Responsibility Principle
Cada clase tiene **una única responsabilidad**:  
- Modelos solo representan entidades  
- Repositorios solo manejan persistencia  
- Servicios solo contienen lógica de negocio  

 O — Open/Closed Principle
La aplicación está **abierta a extensión pero cerrada a modificación**:  
Puedes agregar nuevos repositorios (por ejemplo repositorio SQL) sin modificar el código existente.

 L — Liskov Substitution Principle
Las clases hijas pueden sustituir a sus padres sin romper el sistema.  
Los repositorios en memoria cumplen las interfaces definidas.

 I — Interface Segregation Principle
Cada interfaz contiene solo los métodos necesarios.  
Nada obliga a implementar métodos innecesarios.

 D — Dependency Inversion Principle
Los servicios dependen de **abstracciones (interfaces)**, no de implementaciones concretas.

COMO EJECUTAR EL CODIGO, CON EL SIGUIENTE COMANDO:

python -m main




LOGS DE LA TERMINAL
<img width="579" height="788" alt="image" src="https://github.com/user-attachments/assets/037d6dc9-21e7-49ca-945e-1a57ff0f4978" />
<img width="567" height="784" alt="image" src="https://github.com/user-attachments/assets/e2f85ac2-4117-45ec-918d-dc5b9249e312" />
<img width="556" height="668" alt="image" src="https://github.com/user-attachments/assets/6567b1d2-4eac-4e4d-8e00-5a8db584b386" />



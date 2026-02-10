import enum

class UserRoleEnum(enum.Enum):
    READER = 'Reader'
    LIBRARIAN = 'Librarian'
    SALESMAN = 'Salesman'
    AUTHOR = 'Author'
# Library System – Flask REST API

A Flask-based REST API for managing a library system with user authentication, role-based access control, book management, and order processing.



## Practical Tasks

### Task 1: Full Refactoring

Refactor the monolithic application into the project structure shown above.

**Steps:**

1. Create the `library_system/` folder with all subdirectories
2. Create `config.py` with `DevelopmentConfig`
3. Create `db.py` with a standalone `SQLAlchemy()` instance
4. Create `app.py` with the `create_app()` factory
5. Move models into `models/`, schemas into `schemas/`, etc.
6. Test that the application starts without errors

**Tip:** Start with `models/`, then `schemas/`, then `managers/`, and finally `resources/`.

---

### Task 2: Database & Migrations

```bash
flask db init
flask db migrate -m "Create users table"
flask db upgrade
```

Verify the `users` table exists in PostgreSQL:

```bash
psql -d store -c "\dt"
```

---

### Task 3: Testing with Postman

#### 3.1 Register a Reader

```
POST /register
Content-Type: application/json

{
  "email": "reader@test.com",
  "password": "Test123!",
  "user_name": "TestReader",
  "role": "READER"
}
```

**Expected:** `201 Created` with token

#### 3.2 Register with Weak Password

```
POST /register
Content-Type: application/json

{
  "email": "test@test.com",
  "password": "test123",
  "user_name": "Test"
}
```

**Expected:** `400 Bad Request` – password validation error

#### 3.3 Register Duplicate Email

```
POST /register
Content-Type: application/json

{
  "email": "reader@test.com",
  "password": "Test123!",
  "user_name": "TestReader",
  "role": "READER"
}
```

**Expected:** `400 Bad Request` – "Email already registered"

#### 3.4 Login Success

```
POST /login
Content-Type: application/json

{
  "email": "reader@test.com",
  "password": "Test123!"
}
```

**Expected:** `200 OK` with token

#### 3.5 Login with Wrong Password

```
POST /login
Content-Type: application/json

{
  "email": "reader@test.com",
  "password": "WrongPass1!"
}
```

**Expected:** `401 Unauthorized` – "Invalid credentials"

#### 3.6 Get Profile as AUTHOR

```
GET /login
Authorization: Bearer <author_token>
```

**Expected:** `200 OK` with user profile

#### 3.7 Get Profile as READER

```
GET /login
Authorization: Bearer <reader_token>
```

**Expected:** `403 Forbidden` – requires AUTHOR role

> **Important:** Save all tests in a Postman Collection and export as JSON.

---

### Task 4: Book Management

#### 4.1 Create BookModel

```python
# models/book.py
class BookModel(db.Model):
    __tablename__ = 'books'

    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    isbn = db.Column(db.String(13), unique=True, nullable=False)
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, default=0)
    created_on = db.Column(db.DateTime, server_default=func.now())
    updated_on = db.Column(db.DateTime, server_default=func.now(), onupdate=func.now())
```

#### 4.2 Create BookManager

Implement the following methods in `managers/book.py`:

| Method | Description | Access |
|--------|-------------|--------|
| `create(book_data, librarian_id)` | Create a new book | LIBRARIAN only |
| `get_all()` | Return all books | All roles |
| `get_by_id(book_id)` | Return a book by ID | All roles |
| `update(book_id, book_data)` | Update a book | LIBRARIAN only |
| `delete(book_id)` | Delete a book | LIBRARIAN only |
| `search(query)` | Search by title or author | All roles |

#### 4.3 Create Schemas

**Request schemas** (`schemas/request/book.py`):

- `BookCreateSchema` – validates title, author, isbn, price, quantity
- `BookUpdateSchema` – same fields but none required (partial update)

**Response schema** (`schemas/response/book.py`):

- `BookResponseSchema` – includes id, title, author, isbn, price, quantity, created_on

#### 4.4 Create Resources (Endpoints)

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/books` | List all books | All roles |
| POST | `/books` | Create a book | LIBRARIAN |
| GET | `/books/<id>` | Get book details | All roles |
| PUT | `/books/<id>` | Update a book | LIBRARIAN |
| DELETE | `/books/<id>` | Delete a book | LIBRARIAN |
| GET | `/books/search?q=<query>` | Search books | All roles |

**Hint:** Use `@permission_required(UserRoleEnum.LIBRARIAN)` for protected endpoints.

---

### Task 5: Order Management (SALESMAN Role)

#### 5.1 Create OrderModel

```python
# models/enums.py
class OrderStatusEnum(enum.Enum):
    PENDING = 'Pending'
    COMPLETED = 'Completed'
    CANCELLED = 'Cancelled'

# models/order.py
class OrderModel(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    book_id = db.Column(db.String, db.ForeignKey('books.id'), nullable=False)
    reader_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    status = db.Column(db.Enum(OrderStatusEnum), default=OrderStatusEnum.PENDING)
    created_on = db.Column(db.DateTime, server_default=func.now())
    updated_on = db.Column(db.DateTime, server_default=func.now(), onupdate=func.now())

    book = db.relationship('BookModel', backref='orders')
    reader = db.relationship('UserModel', backref='orders')
```

#### 5.2 Functionality

| Feature | Description |
|---------|-------------|
| Create order | Readers can create orders; `total_price` is auto-calculated (`book.price × quantity`) |
| View orders | Salesmen can view all orders |
| Process order | Salesmen can mark orders as COMPLETED |
| Stock validation | Verify sufficient book quantity before completing an order |
| Stock update | When processing an order, reduce the book's quantity |

#### 5.3 Suggested Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | `/orders` | Create an order | READER |
| GET | `/orders` | List all orders | SALESMAN |
| GET | `/orders/<id>` | Get order details | SALESMAN / owner |
| PUT | `/orders/<id>/complete` | Process (complete) order | SALESMAN |
| PUT | `/orders/<id>/cancel` | Cancel order | SALESMAN |

---

## Roles Summary

| Role | Permissions |
|------|-------------|
| READER | Register, login, browse books, create orders |
| LIBRARIAN | Full book CRUD (create, update, delete) |
| SALESMAN | View and process orders |
| AUTHOR | View own profile |

---

## Technologies

- **Flask** + Flask-RESTful – REST API framework
- **SQLAlchemy** + Flask-SQLAlchemy – ORM
- **Flask-Migrate** – Database migrations (Alembic)
- **Marshmallow** – Request/response validation and serialization
- **PyJWT** – JSON Web Token authentication
- **Flask-HTTPAuth** – Bearer token authentication
- **password-strength** – Password policy validation
- **python-decouple** – Environment variable management
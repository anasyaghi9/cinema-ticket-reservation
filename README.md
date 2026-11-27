# 🎬 Cinema Ticket Reservation API

A RESTful API for managing cinema ticket reservations, built with **Python, Django, and Django REST Framework (DRF)**.

This project explores different approaches to building REST APIs in Django, from traditional Django views to advanced Django REST Framework features, including serializers, generic views, viewsets, routers, authentication, and custom permissions.

## 🚀 Project Overview

The API provides a foundation for managing cinema-related data, including:

- **Guests:** Manage guest information and contact details.
- **Movies:** Manage movie information and cinema halls.
- **Reservations:** Manage reservation records.
- **Posts:** Manage user-authored posts with custom permissions.

The project also demonstrates multiple ways to implement CRUD operations using Django REST Framework.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Django 6.1.1 | Web Framework |
| Django REST Framework 3.18.0 | REST API Development |
| SQLite | Database |
| Django REST Framework Token Auth | Token Authentication Support |

## ✨ Key Concepts & Features

### 1. Multiple API Implementation Approaches

The project demonstrates different implementation styles:

- Function-Based Views (FBV).
- Class-Based Views (CBV).
- APIView.
- Mixins and GenericAPIView.
- Generic Views.
- ModelViewSet and DefaultRouter.

### 2. Serialization

Uses Django REST Framework ModelSerializers to convert Django model instances into JSON representations and validate incoming data.

### 3. Authentication

Includes the DRF token authentication endpoint for obtaining authentication tokens.

### 4. Custom Permissions

Implements a custom `IsAuthorOrReadOnly` permission:

- Allows read-only access to safe HTTP methods.
- Restricts modification to the object author.

### 5. CRUD Operations

Provides API routes for creating, retrieving, updating, and deleting records.

## 📁 Project Structure

```text
cinema-ticket-reservation/
│
├── project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tickets/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── permissions.py
│   ├── views.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

- Python
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/anasyaghi9/cinema-ticket-reservation.git

cd cinema-ticket-reservation
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

The development server will be available at:

```text
http://127.0.0.1:8000/
```

## 🔗 API Endpoints

The project exposes several endpoint styles to demonstrate different DRF implementations.

### Guests

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/rest/FBV` | List and create guests |
| GET, PUT | `/rest/FBV/<id>` | Retrieve and update a guest |
| GET, POST | `/rest/CBV` | Class-based guest operations |
| GET, PUT, DELETE | `/rest/CBV/<id>` | Guest detail operations |
| GET, POST | `/rest/mixins/` | List and create guests |
| GET, PUT, DELETE | `/rest/mixins/<id>` | Guest detail operations |
| GET, POST | `/rest/generac_list` | Generic list and create |
| GET, PUT, DELETE | `/rest/generac_pk/<id>` | Generic detail operations |

### ViewSet & Router Endpoints

Base URL:

```text
/rest/viewset/
```

| Endpoint | Description |
|---|---|
| `/guests/` | Guest management |
| `/move/` | Movie management |
| `/reservations/` | Reservation management |

### Additional Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/rest/find_move` | Filter movies by hall and movie name |
| POST | `/rest/create_reservation` | Reservation creation endpoint |
| POST | `/api-token-auth` | Obtain an authentication token |
| GET, PUT, DELETE | `/post/generics/<id>` | Post operations with custom permissions |

## 🔐 Authentication

The project includes Django REST Framework's built-in token authentication endpoint.

To obtain a token:

```http
POST /api-token-auth
Content-Type: application/json
```

Example request:

```json
{
    "username": "your_username",
    "password": "your_password"
}
```

## 🧠 Learning Objectives

This project demonstrates practical understanding of:

- RESTful API development.
- Django ORM and model relationships.
- Data serialization and validation.
- HTTP methods and status codes.
- Function-based and class-based API views.
- Generic views, mixins, and viewsets.
- URL routing and endpoint organization.
- Authentication and custom permission classes.

## 👨‍💻 Author

**Anas Atallah Yaghi**

Junior Backend Developer | Python & Django

- GitHub: [@anasyaghi9](https://github.com/anasyaghi9)
- LinkedIn: [Anas Yaghi](https://www.linkedin.com/in/anas-yaghi-a431aa287/)
- Email: anasyaghi99@gmail.com

---

*Built as a practical backend learning project to explore Django REST Framework and different approaches to designing RESTful APIs.*

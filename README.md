# Book Management API

A backend project built with **FastAPI** and **MongoDB Atlas** for managing books with secure user authentication.

## Features
- User **registration** and **login** with JWT-based authentication.
- **CRUD operations** for books (Create, Read, Update, Delete).
- Fetch all books or a specific book by ID.
- Secure and modular API design with CORS support.

## Tech Stack
- **Python 3.13**
- **FastAPI**
- **MongoDB Atlas (NoSQL database)**
- **JWT Authentication**

## 📂 Project Structure
book_management/
│── app/
│ ├── main.py # Entry point
│ ├── database.py # MongoDB connection
│ ├── models.py # Pydantic models
│ ├── auth.py # JWT & password hashing
│ ├── routes_user.py # User endpoints
│ ├── routes_books.py # Book endpoints
│── venv/ # Virtual environment
│── requirements.txt # Dependencies



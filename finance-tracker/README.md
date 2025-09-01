# 💰 Personal Finance Tracker API

A robust, production-ready REST API for personal financial management built with FastAPI, SQLAlchemy, and modern Python practices. This project demonstrates full-stack development skills with authentication, database design, and RESTful API implementation.

## 🚀 Features

- **🔐 Secure Authentication System**
  - JWT-based token authentication
  - Password hashing with bcrypt
  - User registration and login endpoints

- **💳 Transaction Management**
  - Create, read, update, and delete financial transactions
  - Categorize transactions (income, expenses, etc.)
  - Track transaction amounts, descriptions, and timestamps
  - User-specific transaction isolation

- **🗄️ Database Design**
  - SQLite database with SQLAlchemy ORM
  - Proper relationship modeling between users and transactions
  - Indexed queries for optimal performance
  - Data validation and constraints

- **🛡️ Security Features**
  - CORS middleware for cross-origin requests
  - Input validation with Pydantic schemas
  - SQL injection protection through ORM
  - Secure password storage

## 🛠️ Tech Stack

- **Backend Framework**: FastAPI 0.115.0
- **Database ORM**: SQLAlchemy 2.0.34
- **Data Validation**: Pydantic 2.9.2
- **Authentication**: JWT with python-jose
- **Password Security**: bcrypt with passlib
- **Server**: Uvicorn with ASGI
- **Database**: SQLite (easily configurable for PostgreSQL/MySQL)

## 📋 Prerequisites

- Python 3.8+
- pip package manager

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd finance-tracker
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - Alternative Docs: http://localhost:8000/redoc
   - Base URL: http://localhost:8000

## 📚 API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login (returns JWT token)

### Transactions
- `GET /transactions/` - List user's transactions
- `POST /transactions/` - Create new transaction
- `GET /transactions/{id}` - Get specific transaction
- `PUT /transactions/{id}` - Update transaction
- `DELETE /transactions/{id}` - Delete transaction

## 🗄️ Database Schema

### Users Table
- `id`: Primary key
- `email`: Unique email address
- `password_hash`: Encrypted password

### Transactions Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `amount`: Transaction amount (positive/negative)
- `description`: Transaction description
- `category`: Transaction category
- `occurred_at`: Timestamp

## 🔧 Project Structure

```
finance-tracker/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # SQLAlchemy database models
│   ├── schemas.py           # Pydantic data validation schemas
│   ├── db.py               # Database configuration and session management
│   ├── deps.py             # Dependency injection utilities
│   ├── security.py         # Authentication and security functions
│   ├── settings.py         # Application configuration
│   └── routers/            # API route modules
│       ├── auth.py         # Authentication endpoints
│       └── transactions.py # Transaction management endpoints
├── requirements.txt         # Python dependencies
└── README.md              # This file
```

## 🧪 Testing the API

1. **Register a new user**
   ```bash
   curl -X POST "http://localhost:8000/auth/register" \
        -H "Content-Type: application/json" \
        -d '{"email": "user@example.com", "password": "securepassword"}'
   ```

2. **Login to get JWT token**
   ```bash
   curl -X POST "http://localhost:8000/auth/login" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "username=user@example.com&password=securepassword"
   ```

3. **Create a transaction (use the token from login)**
   ```bash
   curl -X POST "http://localhost:8000/transactions/" \
        -H "Authorization: Bearer YOUR_JWT_TOKEN" \
        -H "Content-Type: application/json" \
        -d '{"amount": 50.00, "description": "Grocery shopping", "category": "Food"}'
   ```

## 🚀 Deployment Considerations

- **Production Database**: Replace SQLite with PostgreSQL or MySQL
- **Environment Variables**: Use `.env` files for configuration
- **HTTPS**: Implement SSL/TLS for production
- **Rate Limiting**: Add API rate limiting middleware
- **Logging**: Implement comprehensive logging
- **Monitoring**: Add health check endpoints

## 🔒 Security Features

- JWT token-based authentication
- Password hashing with bcrypt
- Input validation and sanitization
- CORS configuration
- SQL injection protection
- User data isolation

## 📈 Future Enhancements

- [ ] Budget tracking and alerts
- [ ] Financial reports and analytics
- [ ] Multi-currency support
- [ ] Recurring transaction management
- [ ] Export functionality (CSV, PDF)
- [ ] Mobile app integration
- [ ] Real-time notifications
- [ ] Data backup and recovery

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Developer

**Your Name** - [Your GitHub](https://github.com/yourusername)

This project demonstrates proficiency in:
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM and migrations
- **RESTful API Design** - Clean, scalable API architecture
- **Authentication & Security** - JWT, password hashing, CORS
- **Database Design** - Relational modeling and optimization
- **Python Best Practices** - Type hints, dependency injection, error handling

---

⭐ **Star this repository if you find it helpful!** 
# 🚀 Smart Personal Finance & Budget Tracker

An enterprise-grade, secure, and fully automated **Personal Finance & Budget Tracking API** built with Python and **Django REST Framework (DRF)**. This project implements clean code architecture, service layer patterns, robust security features, and automated Continuous Integration (CI).

[![Django CI](https://github.com)](https://github.com)
![Django Version](https://shields.io)
![Python Version](https://shields.io)
![Architecture](https://shields.io)

---

## ✨ Key Features

- **🔒 Secure JWT Authentication:** Stateless token-based user onboarding, authentication, and secure login utilizing `djangorestframework-simplejwt`.
- **💼 Advanced Transaction Engine:** Multi-category tracking (Income vs Expense) with composite database indexes to optimize high-volume queries.
- **📊 Business Logic Isolation (Service Layer):** High-performance analytical logic separated from views to handle real-time monthly budget summaries and aggregates at the database level.
- **🛡️ Defensive Data Integrity:** Multi-layered input validations preventing zero/negative balances and unauthorized cross-user data leakage.
- **⚙️ Automated CI Pipeline:** Fully automated testing and code style formatting guidelines powered by GitHub Actions, Pytest, and Flake8.

---

## 🏛️ System Architecture

This project is built using a **Modular Service-Oriented Architecture** rather than the basic fat-model/fat-view approach. This ensures extreme scalability for high-traffic real-world applications.

```text
smart_finance_tracker/
├── core/                  # Global Configuration & JWT Middlewares
├── backend/               # Core Banking Application
│   ├── models.py          # Strict DB Constraints & Composite Indexes
│   ├── services.py        # Centralized Business Logic (Service Layer)
│   ├── serializers.py     # Data Validation & Transformation Layer
│   ├── views.py           # Thin Controllers handling HTTP Requests
│   └── tests/             # Scalable Test Architecture (AAA Pattern)
```

---

## 🛠️ Tech Stack & Tools

- **Backend:** Python 3.12, Django 6.1, Django REST Framework (DRF)
- **Database:** PostgreSQL / SQLite
- **Security:** JWT (JSON Web Tokens), `django-environ` (Environment Safety)
- **Testing & Quality:** Pytest, Pytest-Django, Flake8 Linters
- **CI/CD Automation:** GitHub Actions

---

## 🚀 Getting Started Locally

### 1. Prerequisites
Make sure you have **Python 3.12+** and **Git** installed on your system.

### 2. Installation
```bash
# Clone the repository
git clone https://github.com
cd smart_finance_tracker

# Setup virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Setup
Create a `.env` file in the root directory:
```env
DEBUG=True
SECRET_KEY=your-local-development-secret-key
ALLOWED_HOSTS=127.0.0.1,localhost
```

### 4. Database Migrations & Server Setup
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
The local server will spin up at `http://127.0.0`.

---

## 🧪 Enterprise Testing Suite

This project follows the **Arrange-Act-Assert (AAA) pattern** and utilizes customized Pytest fixtures to test features without causing database performance bottlenecks.

To run the entire test suite locally, execute:
```bash
pytest
```

---

## 🔗 Key API Endpoints

| Endpoint | Method | Authentication | Description |
| :--- | :--- | :--- | :--- |
| `/api/auth/login/` | `POST` | Public | Obtain JWT Access & Refresh Token |
| `/api/auth/refresh/` | `POST` | Public | Renew expired Access Token |
| `/api/categories/` | `GET/POST` | Private (JWT) | Manage income/expense categories |
| `/api/transactions/` | `GET/POST` | Private (JWT) | Record financial transactions |
| `/api/transactions/monthly-summary/` | `GET` | Private (JWT) | Fetch calculated monthly balance statement |

---

## 📄 License
This project is licensed under the MIT License.
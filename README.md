# 🚀 FastAPI CRUD Project

A professional REST API built with FastAPI for managing users with full CRUD operations.

---

## ✨ Features

* ✅ Create User
* 📄 Get All Users
* 🔍 Get Single User
* ✏️ Update User (PUT & PATCH)
* ❌ Delete User
* 📦 Clean project structure
* ⚡ FastAPI auto docs (Swagger UI)

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Database:** SQLite
* **ORM:** SQLAlchemy
* **Validation:** Pydantic
* **Server:** Uvicorn

---

## 📂 Project Structure

```
app/
 ├── main.py
 ├── models.py
 ├── schemas.py
 ├── database.py
 └── routes/
      └── user.py
```

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/your-username/fastapi-crud.git
cd fastapi-crud

# Create virtual environment
python -m venv env

#active virtual Environment
source env\Scripts\activate   # Windows
#or
env\Scripts\activate
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload
```

---

## 🌐 API Documentation

After running the server:

* Swagger UI 👉 http://127.0.0.1:8000/docs
* ReDoc 👉 http://127.0.0.1:8000/redoc

---

## 🧪 Sample Request

### Sample API

POST /users/
GET /users/
PUT /users/{id}
DELETE /users/{id}

### Create User

```json
{
  "full_name": "Rifat Hossain",
  "username": "rifat_dev",
  "email": "rifat@gmail.com",
  "phone": "01712345678",
  "age": 22,
  "gender": "male",
  "address": "Dhaka"
}
```

### Update User

```json
{
    "username": "sharmin_dev",
    "phone": "01712345685",
    "gender": "female",
    "full_name": "Sharmin Akter",
    "email": "sharmin@gmail.com",
    "age": 25,
    "address": "Rangpur",
}
```

---

## 🔥 API Endpoints

| Method | Endpoint    | Description     |
| ------ | ----------- | --------------- |
| POST   | /users/     | Create user     |
| GET    | /users/     | Get all users   |
| GET    | /users/{id} | Get single user |
| PUT    | /users/{id} | Full update     |
| PATCH  | /users/{id} | Partial update  |
| DELETE | /users/{id} | Delete user     |

---

## ⚠️ Notes

* Ensure all required fields are provided for PUT requests
* Use PATCH for partial updates
* Emails must be valid

---

## 📌 Future Improvements

* 🔐 JWT Authentication
* 🔍 Search & Filter
* 📄 Pagination
* 🧪 Unit Testing

---

## 👨‍💻 Author

**Hasan Morshed**
Backend Developer (FastAPI)

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

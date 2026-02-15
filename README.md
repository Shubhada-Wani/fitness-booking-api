Fitness Studio Booking API
--Project Overview

This is a backend API for a fictional fitness studio built with FastAPI.

--Users can:

1.Sign up & log in (JWT authentication)

2.View all upcoming fitness classes

3.Create new classes (authenticated users only)

4.Book available classes with slot validation

5.View their own bookings

6.All class times are stored in IST.

--Tech Stack

1.Language: Python 3.12+

2.Framework: FastAPI

3.Database: SQLite

4.ORM: SQLAlchemy

5.Authentication: JWT (Bearer Token)

6.Other: Pydantic, Passlib, Python-Jose

--Setup Instructions

1.Clone the repo

git clone https://github.com/yourusername/fitness_booking.git
cd fitness_booking


2.Install dependencies

pip install -r requirements.txt


3.Run the server

uvicorn app.main:app --reload


4.The API will be live at: http://127.0.0.1:8000

--API Endpoints
1. Signup

POST /signup

Body:

{
  "name": "Alice",
  "email": "alice@example.com",
  "password": "password123"
}


Response:

{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com"
}

2. Login

POST /login

Body:

{
  "email": "alice@example.com",
  "password": "password123"
}


Response:

{
  "access_token": "<JWT_TOKEN>",
  "token_type": "bearer"
}

3. Create Class (Auth required)

POST /classes

Headers:

Authorization: Bearer <JWT_TOKEN>


Body:

{
  "name": "Yoga Flow",
  "dateTime": "2025-06-15T10:00:00",
  "instructor": "John Doe",
  "availableSlots": 20
}

4. List Classes

GET /classes

Response:

[
  {
    "id": 1,
    "name": "HIIT Session",
    "dateTime": "2025-06-18T08:00:00",
    "instructor": "Jane Smith",
    "availableSlots": 10
  }
]

5. Book a Class (Auth required)

POST /book

Headers:

Authorization: Bearer <JWT_TOKEN>


Body:

{
  "class_id": 1,
  "client_name": "Alice",
  "client_email": "alice@example.com"
}


Validations:

Checks available slots

Prevents overbooking

Deducts slot on successful booking

6. View Bookings (Auth required)

GET /bookings

Headers:

Authorization: Bearer <JWT_TOKEN>


Response:

[
  {
    "id": 1,
    "class_id": 1,
    "user_id": 1,
    "client_name": "Alice",
    "client_email": "alice@example.com"
  }
]

--cURL Examples
1.Signup
curl -X POST http://127.0.0.1:8000/signup \
-H "Content-Type: application/json" \
-d '{"name":"Alice","email":"alice@example.com","password":"password123"}'

2.Login
curl -X POST http://127.0.0.1:8000/login \
-H "Content-Type: application/json" \
-d '{"email":"alice@example.com","password":"password123"}'

3.Create Class
curl -X POST http://127.0.0.1:8000/classes \
-H "Authorization: Bearer <JWT_TOKEN>" \
-H "Content-Type: application/json" \
-d '{"name":"Yoga Flow","dateTime":"2025-06-15T10:00:00","instructor":"John Doe","availableSlots":20}'

4.Book Class
curl -X POST http://127.0.0.1:8000/book \
-H "Authorization: Bearer <JWT_TOKEN>" \
-H "Content-Type: application/json" \
-d '{"class_id":1,"client_name":"Alice","client_email":"alice@example.com"}'

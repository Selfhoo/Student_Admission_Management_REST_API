# Student Admission Management REST API

A clean, modular REST API built with FastAPI, Pydantic v2, and SQLAlchemy ORM (SQLite) for managing student admissions.

## Tech Stack
- Python 3.12+
- FastAPI & Uvicorn
- Pydantic v2
- SQLAlchemy ORM + SQLite

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone <your-github-repo-url>
   cd student-admission-api
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # Mac/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

5. Open interactive API docs at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint | Description | Success Code |
| :--- | :--- | :--- | :--- |
| `POST` | `/students` | Create a new student | `201 Created` |
| `GET` | `/students` | Get all students | `200 OK` |
| `GET` | `/students/statistics` | Get total & per-year student counts | `200 OK` |
| `GET` | `/students/{id}` | Get a student by ID | `200 OK` |
| `PUT` | `/students/{id}` | Update a student by ID | `200 OK` |
| `DELETE` | `/students/{id}` | Delete a student by ID | `204 No Content` |

## Sample Request Payload (`POST /students`)

```json
{
  "name": "Priya Nair",
  "email": "priya.nair@example.com",
  "phone": "9876543210",
  "year": 1
}
```

## Postman Collection

A ready-to-use Postman Collection v2.1 file is included in this repository: `Student Admission API.postman_collection`.

To use it:
1. Open Postman (Desktop app or VS Code extension).
2. Click Import and select `Student Admission API.postman_collection`.
3. Start the server (`uvicorn main:app --reload`) and run the requests.
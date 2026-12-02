from fastapi import FastAPI

import models
from database import engine
from routers import students

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Admission Management API",
    description="A clean REST API for managing student admission.",
)

app.include_router(students.router)

@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "Message": "Student Admission Management API is running."}
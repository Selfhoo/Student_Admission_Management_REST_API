from sqlalchemy import func
from sqlalchemy.orm import Session

import models
import schema

def get_student_by_id(db: Session, student_id: int) -> models.Student | None:
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def get_student_by_email(db: Session, email: str) -> models.Student | None:
    return db.query(models.Student).filter(models.Student.email == email).first()

def get_all_students(db: Session) -> list[models.Student]:
    return db.query(models.Student).all()

def create_student(db: Session, student_data: schema.StudentCreate)  -> models.Student:
    new_student = models.Student(**student_data.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def update_student(
        db: Session,
        db_student: models.Student,
        student_data: schema.StudentUpdate,
    ) -> models.Student:

    for field, value in student_data.model_dump().items():
        setattr(db_student, field, value)

    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, db_student: models.Student) -> None:
    db.delete(db_student)
    db.commit()

def get_student_statistics(db: Session) -> dict:
    total = db.query(func.count(models.Student.id)).scalar() or 0

    rows = (
        db.query(models.Student.year, func.count(models.Student.id))
        .group_by(models.Student.year)
        .all()
    )

    per_year = {1: 0, 2: 0, 3:0, 4:0}
    for year,count in rows:
        per_year[year] = count

    return {"total_students": total, "students_per_year": per_year}




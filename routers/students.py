from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


import crud
import schema
from database import get_db

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("",response_model=schema.StudentResponse,status_code=status.HTTP_201_CREATED,)
def create_student(
    student: schema.StudentCreate,
    db: Session = Depends(get_db),
):
    existing = crud.get_student_by_email(db, email=student.email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A student with email '{student.email}' already exists.",
        )

    try:
        return crud.create_student(db=db, student_data=student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A student with email '{student.email}' already exists.",
        )

@router.get("/statistics", response_model=schema.StudentStatistics)
def read_student_statistics(db:Session = Depends(get_db)):
    return crud.get_student_statistics(db=db)

@router.get("", response_model=list[schema.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    return crud.get_all_students(db=db)


@router.get("/{student_id}", response_model=schema.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student_by_id(db=db, student_id=student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )
    return student

@router.put("/{student_id}", response_model=schema.StudentResponse)
def update_student(
    student_id: int,
    student_data: schema.StudentUpdate,
    db: Session = Depends(get_db),
):
    db_student = crud.get_student_by_id(db=db, student_id=student_id)
    if not db_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )

    existing_email = crud.get_student_by_email(db, email=student_data.email)
    if existing_email and existing_email.id != student_id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Email '{student_data.email}' is already registered to another student",
        )

    try:
        return crud.update_student(db=db, db_student=db_student, student_data=student_data)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
           status_code=status.HTTP_409_CONFLICT,
           detail=f"Email '{student_data.email}' is already registered to another student,",
        )

@router.delete('/{student_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student_by_id(db=db, student_id=student_id)
    if not db_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Student with ID {student_id} not found.',
        )
    crud.delete_student(db=db, db_student=db_student)
    return None



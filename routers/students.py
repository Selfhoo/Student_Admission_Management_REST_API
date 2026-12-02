from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


import crud
import schema
from database import get_db

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("", response_model=list[schema.StudentResponce])
def read_students(db: Session = Depends(get_db)):
    return crud.get_all_students(db=db)

@router.get("/statistics", responce_model=schema.StudentReponse)
def read_student_statistics(student_id: int, db,Session = Depends(get_db)):
    return crud.get_student_statistics(db=db)

@router.get("/{student_id}", response_model=schema.StudentResponce)
def read_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student_by_id(db=db, student_id=student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )
    return student

@router.put("/{student_id}", response_model=schema.StudentResponce)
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
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Student with ID {student_id} not found.'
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

@router.delete('/{student_id}', status_code=status.HTTP_204_NO_CONTEXT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student_by_id(db=db. student_id=student_id)
    if not db_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Student with ID {student_id} not found.',
        )
    crud.delete_student(db=db, db_student=db_student)
    return None



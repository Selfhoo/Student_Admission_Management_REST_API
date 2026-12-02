from pydantic import BaseModel, ConfigDict , EmailStr, Field, field_validator

class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Dheeraj Chaudhari"])
    email: EmailStr = Field(..., examples=["dheerajptc2004@gmail.com"])
    phone: str = Field(..., examples=["9975376814"])
    year: int = Field(..., ge=1 , le=4, examples=[2])

    @field_validator("name")
    @classmethod
    def validate_name_not_blank(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Name cannot be empty or contain only spaces.")
        return cleaned

    @field_validator("phone")
    @classmethod
    def validate_phone_ten_digits(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned.isdigit() or len(cleaned) != 10:
            raise ValueError("Phone number must be exaclty 10 digits (numbers only)")
        return cleaned

    @field_validator("email")
    @classmethod
    def normalize_email(Cls, value: EmailStr) -> str:
        return str(value).lower()

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass 

class StudentResponse(StudentBase):
    pass 

    id: int



    model_config = ConfigDict(from_attributes=True)

class StudentStatistics(BaseModel):

    total_students: int
    students_per_year: dict[int, int]


#Employee validation

from pydantic import BaseModel, EmailStr, Field


class EmployeeCreate(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    department: str = Field(
        min_length=2,
        max_length=100
    )

    designation: str = Field(
        min_length=2,
        max_length=100
    )

    salary: float = Field(
        ge=0,
        le=100000000
    )


class EmployeeUpdate(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    department: str = Field(
        min_length=2,
        max_length=100
    )

    designation: str = Field(
        min_length=2,
        max_length=100
    )

    salary: float = Field(
        ge=0,
        le=100000000
    )


class EmployeeResponse(BaseModel):

    id: int

    full_name: str

    email: EmailStr

    department: str

    designation: str

    salary: float

from pydantic import BaseModel, EmailStr, Field


class EmployeeCreate(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    department: str = Field(
        min_length=2,
        max_length=100
    )

    designation: str = Field(
        min_length=2,
        max_length=100
    )

    salary: float = Field(
        ge=0,
        le=100000000
    )


class EmployeeUpdate(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    department: str = Field(
        min_length=2,
        max_length=100
    )

    designation: str = Field(
        min_length=2,
        max_length=100
    )

    salary: float = Field(
        ge=0,
        le=100000000
    )


class EmployeeResponse(BaseModel):

    id: int

    full_name: str

    email: EmailStr

    department: str

    designation: str

    salary: float
'''Class	      Purpose
EmployeeCreate	-  Validates new employee information
EmployeeUpdate	-  Validates updated employee information
EmployeeResponse-  Defines the information returned by the API'''
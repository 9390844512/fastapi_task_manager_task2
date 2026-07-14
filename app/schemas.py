from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    full_name: str = Field(
        min_length=2,
        max_length=100,
        examples=["Lohith Kumar"],
    )
    email: EmailStr = Field(
        examples=["lohith@example.com"],
    )
    password: str = Field(
        min_length=6,
        max_length=100,
        examples=["Password@123"],
    )


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: int | None = None


class TaskCreate(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=200,
        examples=["Complete FastAPI assignment"],
    )
    description: str | None = Field(
        default=None,
        examples=["Complete authentication and task APIs"],
    )
    status: Literal["Pending", "Completed"] = "Pending"


class TaskUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=200,
    )
    description: str | None = None
    status: Literal["Pending", "Completed"] | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message: str
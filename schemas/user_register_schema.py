from pydantic import BaseModel, EmailStr, Field, constr,validator


class UserCreateSchema(BaseModel):
    full_name: constr(
        min_length=2,
        max_length=100,
        strip_whitespace=True
    ) = Field(
        ...,
        description="Full name of the user. Must be 2–100 characters long.",
        examples=["Niraj Kumar"],
    )

    email: EmailStr = Field(
        ...,
        description="Valid email address of the user.",
        examples=["niraj@example.com"],
    )

    phone_number: constr(
        pattern=r"^[0-9]{10,15}$",
        strip_whitespace=True
    ) = Field(
        ...,
        description="User phone number (10–15 digits, numeric only).",
        examples=["9876543210"],
    )

    password: constr(
        min_length=6,
        max_length=100,
        strip_whitespace=True
    ) = Field(
        ...,
        description="Password must be at least 6 characters long.",
        examples=["StrongPass123"],
    )

    @validator("password")
    def password_strength(cls, v):
        if len(v) < 6:
            raise ValueError("Password must be strong")
        return v

    model_config = {
        "extra": "forbid",            # Reject extra fields
        "from_attributes": True,      # ORM -> Pydantic conversion
        "json_schema_extra": {
            "example": {
                "full_name": "Niraj Kumar",
                "email": "niraj@example.com",
                "phone_number": "9876543210",
                "password": "StrongPass123"
            }
        }
    }

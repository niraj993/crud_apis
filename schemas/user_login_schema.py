from pydantic import BaseModel,EmailStr,Field


class UserLoginSchema(BaseModel):
    email: EmailStr = Field(
        ...,
        description="Valid email address of the user.",
        examples=["niraj@example.com"],
    )
    password:str = Field(...,min_length=6,max_length=100,)
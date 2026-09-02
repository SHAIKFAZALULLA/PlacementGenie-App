from pydantic import BaseModel, ConfigDict, EmailStr, Field


class CurrentUserResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    email: EmailStr
    full_name: str | None
    is_active: bool

class UserUpdateRequest(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)

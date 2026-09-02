from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db

from app.api.dependencies import CurrentUser
from app.schemas.user import CurrentUserResponse, UserUpdateRequest


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=CurrentUserResponse,
)
def get_current_user(
    current_user: CurrentUser,
) -> CurrentUserResponse:
    return CurrentUserResponse.model_validate(
        current_user,
    )

@router.patch(
    "/me",
    response_model=CurrentUserResponse,
)
def update_current_user(
    payload: UserUpdateRequest,
    current_user: CurrentUser,
    db: Session = Depends(get_db),
) -> CurrentUserResponse:
    current_user.full_name = payload.full_name.strip()
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return CurrentUserResponse.model_validate(current_user)

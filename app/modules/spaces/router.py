from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .service import (
    create_space,
    get_space,
    get_spaces_by_user,
    update_space,
    delete_space,
)
from app.integrations.postgres.client import get_db
from .schema import (
    SpaceCreate,
    SpaceUpdate,
    SpaceResponse,
)

SpaceRouter = APIRouter(
    prefix="/spaces",
    tags=["Spaces"],
)


@SpaceRouter.post(
    "",
    response_model=SpaceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create(
    body: SpaceCreate,
    db: Session = Depends(get_db),
):

    user_id = "9c67ed19-97cc-4d47-85f3-eb3ede8c0d3e"

    return create_space(
        db,
        name=body.name,
        description=body.description,
        user_id=user_id,
    )


@SpaceRouter.get(
    "/{space_id}",
    response_model=SpaceResponse,
)
def get(
    space_id: str,
    db: Session = Depends(get_db),
):
    space = get_space(db, space_id)

    if not space:
        raise HTTPException(
            status_code=404,
            detail="Space not found",
        )

    return space


@SpaceRouter.get(
    "",
    response_model=list[SpaceResponse],
)
def list_spaces(
    limit: int,
    offset: int,
    db: Session = Depends(get_db),
):
    user_id = "9c67ed19-97cc-4d47-85f3-eb3ede8c0d3e"

    return get_spaces_by_user(
        db,
        user_id,
    )


@SpaceRouter.put(
    "/{space_id}",
    response_model=SpaceResponse,
)
def update(
    space_id: str,
    body: SpaceUpdate,
    db: Session = Depends(get_db),
):
    space = get_space(db, space_id)

    if not space:
        raise HTTPException(
            status_code=404,
            detail="Space not found",
        )

    return update_space(
        db,
        space,
        name=body.name,
        description=body.description,
    )


@SpaceRouter.delete(
    "/{space_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    space_id: str,
    db: Session = Depends(get_db),
):
    space = get_space(db, space_id)

    if not space:
        raise HTTPException(
            status_code=404,
            detail="Space not found",
        )

    delete_space(db, space)

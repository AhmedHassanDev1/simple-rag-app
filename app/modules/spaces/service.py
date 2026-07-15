from sqlalchemy.orm import Session

from .model import Space

def create_space(
    db: Session,
    *,
    name: str,
    description: str | None,
    user_id: str,
) -> Space:
    space = Space(
        name=name,
        description=description,
        user_id=user_id,
    )

    db.add(space)
    db.commit()
    db.refresh(space)

    return space


def get_space(
    db: Session,
    space_id: str,
) -> Space | None:
    return db.get(Space, space_id)


def get_spaces_by_user(
    db: Session,
    user_id: str,
) -> list[Space]:
    return (
        db.query(Space)
        .filter(Space.user_id == user_id)
        .all()
    )


def get_all_spaces(
    db: Session,
    skip: int = 0,
    limit: int = 20,
) -> list[Space]:
    return (
        db.query(Space)
        .offset(skip)
        .limit(limit)
        .all()
    )


def update_space(
    db: Session,
    space: Space,
    *,
    name: str | None = None,
    description: str | None = None,
) -> Space:
    if name is not None:
        space.name = name

    if description is not None:
        space.description = description

    db.commit()
    db.refresh(space)

    return space


def delete_space(
    db: Session,
    space: Space,
) -> None:
    db.delete(space)
    db.commit()
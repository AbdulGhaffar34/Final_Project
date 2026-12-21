import uuid

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.domain.entities.role import Role
from app.domain.entities.user import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str) -> User | None:
        normalized = email.strip().lower()
        stmt = select(User).options(selectinload(User.roles)).where(User.email == normalized)
        return self.db.scalar(stmt)

    def get_by_identifier(self, identifier: str) -> User | None:
        clean = identifier.strip().lower()
        if not clean:
            return None

        if "@" in clean:
            return self.get_by_email(clean)

        # Local-part sign-in requires an exact, unambiguous match.
        stmt = (
            select(User)
            .options(selectinload(User.roles))
            .where(func.lower(func.substr(User.email, 1, len(clean) + 1)) == clean + "@")
            .order_by(User.is_active.desc(), User.created_at.desc())
            .limit(2)
        )
        matches = list(self.db.scalars(stmt).all())
        if len(matches) == 1:
            return matches[0]
        return None

    def get_by_id(self, user_id: uuid.UUID) -> User | None:
        stmt = select(User).options(selectinload(User.roles)).where(User.id == user_id)
        return self.db.scalar(stmt)

    def list_users(self, offset: int = 0, limit: int = 100) -> list[User]:
        stmt = (
            select(User)
            .options(selectinload(User.roles))
            .order_by(User.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return list(self.db.scalars(stmt).unique().all())

    def create(
        self,
        *,
        email: str,
        full_name: str,
        password_hash: str,
        roles: list[Role],
        is_verified: bool = False,
        campus: str | None = None,
    ) -> User:
        user = User(
            email=email.strip().lower(),
            full_name=full_name,
            password_hash=password_hash,
            roles=roles,
            is_verified=is_verified,
            campus=campus,
        )
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return self.get_by_id(user.id)

    def save(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return self.get_by_id(user.id)

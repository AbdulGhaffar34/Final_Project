import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field, field_validator

from app.domain.campus import CampusName


class NonEmptyName(BaseModel):
    @field_validator("full_name", check_fields=False)
    @classmethod
    def trimmed_name(cls, value: str | None) -> str | None:
        if value is not None:
            value = value.strip()
            if len(value) < 2:
                raise ValueError("Full name must contain at least two non-whitespace characters")
        return value


class UserRegister(NonEmptyName):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    full_name: str = Field(min_length=2, max_length=160)
    password: str = Field(min_length=12, max_length=128)
    campus: CampusName | None = None

    @field_validator("email", mode="before")
    @classmethod
    def normalize_email(cls, value):
        return value.strip().lower() if isinstance(value, str) else value


class PublicUserRegister(UserRegister):
    campus: CampusName


class AdminUserCreate(PublicUserRegister):
    role: str = "student"


class UserSelfUpdate(NonEmptyName):
    model_config = ConfigDict(extra="forbid")

    full_name: str | None = Field(default=None, min_length=2, max_length=160)


class AdminUserUpdate(NonEmptyName):
    full_name: str | None = Field(default=None, min_length=2, max_length=160)
    is_active: bool | None = None
    is_verified: bool | None = None
    roles: list[str] | None = None
    campus: CampusName | None = None


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str = Field(min_length=3, max_length=255)
    full_name: str
    campus: CampusName | None = None
    is_active: bool
    is_verified: bool
    roles: list[str] = Field(default_factory=list)
    created_at: datetime

    @computed_field
    @property
    def role(self) -> str | None:
        roles = ("admin", "teacher", "student")
        return next((role.upper() for role in roles if role in self.roles), None)

    @field_validator("roles", mode="before")
    @classmethod
    def role_names(cls, value):
        if value is None:
            return []
        return [item.name if hasattr(item, "name") else str(item) for item in value]


class SignedInUser(UserOut):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class RegistrationResult(UserOut):
    access_token: str | None = None
    token_type: str = "bearer"
    expires_in: int | None = None
    email_verification_required: bool = False

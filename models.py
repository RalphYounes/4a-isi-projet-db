
from datetime import date, datetime, timezone
from sqlmodel import SQLModel, Field
from sqlalchemy import CheckConstraint


class User(SQLModel, table=True):
    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'admin')",
            name="check_user_role"
        ),
        CheckConstraint(
            "length(trim(username)) > 0",
            name="check_username_not_empty"
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True, nullable=False)
    password_hash: str = Field(nullable=False)
    role: str = Field(default="user", nullable=False)
    is_blocked: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )

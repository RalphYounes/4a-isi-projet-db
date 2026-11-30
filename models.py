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



class Product(SQLModel, table=True):
    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "price_cents >= 0",
            name="check_product_price"
        ),
        CheckConstraint(
            "stock_quantity >= 0",
            name="check_product_stock"
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(nullable=False)
    description: str | None = Field(default=None)
    price_cents: int = Field(nullable=False)
    stock_quantity: int = Field(default=0, nullable=False)
    is_available: bool = Field(default=True, nullable=False)
    is_active: bool = Field(default=True, nullable=False)



class Menu(SQLModel, table=True):
    __tablename__ = "menus"

    __table_args__ = (
        CheckConstraint(
            "price_cents >= 0",
            name="check_menu_price"
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(nullable=False)
    description: str | None = Field(default=None)
    price_cents: int = Field(nullable=False)
    is_active: bool = Field(default=True, nullable=False)
    
  
    
class MenuProduct(SQLModel, table=True):
    __tablename__ = "menu_products"

    __table_args__ = (
        CheckConstraint(
            "quantity > 0",
            name="check_menu_product_quantity"
        ),
    )

    menu_id: int = Field(
        foreign_key="menus.id",
        primary_key=True
    )
    product_id: int = Field(
        foreign_key="products.id",
        primary_key=True
    )
    quantity: int = Field(nullable=False)
    


class MenuAvailability(SQLModel, table=True):
    __tablename__ = "menu_availability"

    __table_args__ = (
        CheckConstraint(
            "weekday IS NULL OR weekday BETWEEN 0 AND 6",
            name="check_weekday"
        ),
        CheckConstraint(
            """
            (start_date IS NULL AND end_date IS NULL)
            OR
            (start_date IS NOT NULL AND end_date IS NOT NULL
             AND start_date <= end_date)
            """,
            name="check_availability_dates"
        ),
        CheckConstraint(
            "weekday IS NOT NULL OR start_date IS NOT NULL",
            name="check_availability_not_empty"
        ),
    )

    id: int | None = Field(default=None, primary_key=True)
    menu_id: int = Field(foreign_key="menus.id", nullable=False)
    weekday: int | None = Field(default=None)
    start_date: date | None = Field(default=None)
    end_date: date | None = Field(default=None)
    
    
    
class ClosureDay(SQLModel, table=True):
    __tablename__ = "closure_days"

    closed_date: date = Field(primary_key=True)
    reason: str | None = Field(default=None)

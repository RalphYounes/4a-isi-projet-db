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
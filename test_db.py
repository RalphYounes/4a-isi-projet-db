from datetime import date
from sqlmodel import Session

from database import engine
from models import (
    User, Product, Menu, MenuProduct,
    MenuAvailability, ClosureDay,
    Reservation, ReservationItem
)


with Session(engine) as session:

    user = User(
        username="test_student",
        password_hash="test_hash",
        role="user"
    )

    product = Product(
        name="Test Orange Juice",
        description="Orange juice",
        price_cents=200,
        stock_quantity=20
    )

    menu = Menu(
        name="Test Breakfast Menu",
        description="Breakfast menu",
        price_cents=500
    )

    closure = ClosureDay(
        closed_date=date(2028, 5, 1),
        reason="Holiday"
    )

    session.add_all([user, product, menu, closure])
    session.flush()

    menu_product = MenuProduct(
        menu_id=menu.id,
        product_id=product.id,
        quantity=1
    )

    availability = MenuAvailability(
        menu_id=menu.id,
        weekday=0
    )

    reservation = Reservation(
        user_id=user.id,
        pickup_date=date(2027, 12, 20)
    )

    session.add_all([
        menu_product, availability, reservation
    ])
    session.flush()

    item = ReservationItem(
        reservation_id=reservation.id,
        menu_id=menu.id,
        quantity=1,
        unit_price_cents=500,
        item_name_snapshot="Test Breakfast Menu"
    )

    session.add(item)

    session.commit()

    print("All 8 tables have been tested successfully!")
    
 
    product_to_update = session.get(Product, product.id)
    print(product_to_update)
    
    if product_to_update is not None:
        product_to_update.price_cents = 500
        session.add(product_to_update)
        session.commit()

    if product is not None:
        session.delete(product)
        session.commit()

    from sqlmodel import Session, select

    statement = select(Product)
    products = session.exec(statement).all()
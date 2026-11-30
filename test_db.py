
from sqlmodel import Session, select

from database import engine
from models import Product


with Session(engine) as session:
    product = Product(
        name="Test Sandwich",
        description="Product created for testing",
        price_cents=450,
        stock_quantity=10,
        is_available=True
    )

    session.add(product)
    session.commit()
    session.refresh(product)

    print("Product inserted successfully!")
    print("Product ID:", product.id)


with Session(engine) as session:
    statement = select(Product)
    products = session.exec(statement).all()

    print("\nProducts in the database:")

    for product in products:
        print(
            product.id,
            product.name,
            product.price_cents,
            product.stock_quantity
        )

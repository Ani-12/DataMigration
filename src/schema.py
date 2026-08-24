from sqlalchemy import (BigInteger,Column,Date,MetaData,Table,String, Numeric,TIMESTAMP)
from database import get_postgres_engine

metadata = MetaData()

# customers_tgt = Table(
#     "customers_tgt",
#     metadata,
#     Column("customer_id", BigInteger, primary_key=True, nullable=False),
#     Column("customer_name", String(255), nullable=True),
#     Column("email", String(255), nullable=True),
#     Column("phone", String(50), nullable=True),
#     Column("city", String(100), nullable=True),
#     Column("signup_date", Date, nullable=True),
#     Column("last_modified_date", TIMESTAMP, nullable=True),
# )


# products_tgt = Table(
#     "products_tgt",
#     metadata,
#     Column("product_id", BigInteger, primary_key=True, nullable=False),
#     Column("product_name", String, nullable=False),
#     Column("category", String(100)),
#     Column("price", Numeric(10, 2)),
#     Column("stock_quantity", BigInteger),
#     Column("last_modified_date", TIMESTAMP),
# )


orders_tgt = Table(
    "orders_tgt",
    metadata,
    Column("order_id", BigInteger, primary_key=True, nullable=False),
    Column("customer_id", BigInteger, nullable=False),
    Column("product_id", BigInteger, nullable=False),
    Column("order_date", Date),
    Column("total_amount", Numeric(10, 2)),
    Column("quantity", BigInteger),
    Column("order_status", String(50)),
    Column("last_modified_date", TIMESTAMP),
)

def create_tgt_schema():
    engine = get_postgres_engine()
    metadata.create_all(engine)


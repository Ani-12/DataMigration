from database import get_mysql_engine, get_postgres_engine

mysql_engine = get_mysql_engine()
postgres_engine = get_postgres_engine()
watermark = 

print("MySQL engine is created",mysql_engine)
print("PostgreSQL engine is created",postgres_engine)


with mysql_engine.connect() as connection:
    print("MySQL connection successful")

with postgres_engine.connect() as connection:
    print("PostgresSQL connection successful")


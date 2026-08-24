import os
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

# Load environment variables from .env file
load_dotenv()  


def get_mysql_engine():

    # Accessing env variables
    mysql_host = os.getenv("MYSQL_HOST")
    mysql_port = os.getenv("MYSQL_PORT")
    mysql_database = os.getenv("MYSQL_DATABASE")
    mysql_user =  os.getenv("MYSQL_USER")
    mysql_password = os.getenv("MYSQL_PASSWORD")

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username = mysql_user,
        password = mysql_password,
        host = mysql_host,
        port = mysql_port,
        database = mysql_database)

    engine = create_engine(connection_url)

    return engine

def get_postgres_engine():

    # Accessing env variables
    postgres_host = os.getenv("POSTGRES_HOST")
    postgres_port = os.getenv("POSTGRES_PORT")
    postgres_database = os.getenv("POSTGRES_DATABASE")
    postgres_user =  os.getenv("POSTGRES_USER")
    postgres_password = os.getenv("POSTGRES_PASSWORD")

    # Get database connection details from environment variables for MySQL
    # connection_string = (f"postgresql+psycopg2://{postgres_user}:{postgres_password}"
    #                  f"@{postgres_host}:{postgres_port}/{postgres_database}"
    #                  )

    connection_url = URL.create(
        drivername = "postgresql+psycopg2",
        username = postgres_user,
        password = postgres_password,
        host = postgres_host,
        port = postgres_port,
        database = postgres_database
    )

    engine = create_engine(connection_url)

    return engine


def get_watermark(table_name):

    engine = get_postgres_engine()
    query = text("SELECT last_processed_timestamp FROM pipeline_watermark WHERE table_name = :table_name")

    with engine.connect() as connection:
        result = connection.execute(query,{"table_name":table_name}).scalar_one()

    return result


def update_watermark(table_name, new_timestamp):
    engine = get_postgres_engine()

    query = text("UPDATE pipeline_watermark SET last_processed_timestamp = :new_timestamp WHERE table_name= :table_name")

    with engine.begin() as connection :

        result = connection.execute(query,{"table_name" : table_name,
                                  "new_timestamp" :new_timestamp}
                                  )

        if result.rowcount == 0:
            raise ValueError(f"No watermark found for table {table_name}")

    return new_timestamp
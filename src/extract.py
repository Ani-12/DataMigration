import pandas as pd
from sqlalchemy import text
from database import get_mysql_engine, get_watermark
from config import ALLOWED_TABLES, INCREMENTAL_COLUMNS
from logger import get_logger

# creating a logger object for the extract function
logger = get_logger("extract")


def extract_tables(table_names):
    logger.info("Starting data extraction")

    engine = get_mysql_engine()
    extracted_tables = {}

    for table_name in table_names:
        logger.info(f"extracting table : {table_name}")

        if table_name not in ALLOWED_TABLES:
            logger.error(f"{table_name} is not allowed")
            raise ValueError(f"Table {table_name} is not allowed")
        
        incremental_col = INCREMENTAL_COLUMNS[table_name]
        last_processed = get_watermark(table_name)

        query = text(f"SELECT * FROM {table_name} WHERE {incremental_col}> :last_processed")

        df = pd.read_sql(query, engine, params = {"last_processed" : last_processed})

        extracted_tables[table_name] = df

        logger.info(f"Extracted {len(df)} rows from {table_name}")

    return extracted_tables

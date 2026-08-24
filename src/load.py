import pandas as pd
from database import get_postgres_engine

def load_table(df, tgt_table):

    if df.empty:
        return None

    engine = get_postgres_engine()

    df.to_sql(tgt_table, engine, if_exists = "append", index = False)

    return df["last_modified_date"].max()
    
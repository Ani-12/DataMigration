from extract import extract_tables
from load import load_table
from database import update_watermark

tables = ["customers","products","orders"]

extracted_data = extract_tables(tables)

target_tables = {
    "customers" : "customers_tgt",
    "products" : "products_tgt",
    "orders" : "orders_tgt"
}

for src_table, df in extracted_data.items():

    tgt_table = target_tables[src_table]

    new_watermark = load_table(df, tgt_table)

    if new_watermark is not None:
        update_watermark(src_table,new_watermark)

    print(f"{src_table}->{tgt_table}")
    print(f"New watermark: {new_watermark}")
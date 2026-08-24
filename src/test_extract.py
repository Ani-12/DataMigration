from extract import extract_tables
from database import get_watermark, update_watermark
from clean import (check_completeness,check_uniqueness,check_validity,check_integrity)
from datetime import datetime
from load import load_table



tables = ["customers","products","orders"]


extracted_data = extract_tables(tables)

load_table(
    extracted_data["customers"],
    "customers_tgt"
)

# # watermark testing
# print(get_watermark("orders"))
# update_watermark("orders","2026-08-20 12:00:00")
# print(get_watermark("orders"))


# print(extracted_data)

# for table_name, df in extracted_data.items():
#     print(f"\n---{table_name}---")
#     print(df)

# Temporary tests — we'll make these configuration-driven later

#     if table_name == "customers":
#         print(check_completeness(df,["customer_id"]))
#         print(check_uniqueness(df,["customer_id"]))

#     elif table_name == "products":
#         print(check_completeness(df,["product_id"]))
#         print(check_uniqueness(df,"product_id"))

#     elif table_name == "orders":
#         print(check_completeness(df,["order_id","customer_id", "product_id"]))
#         print(check_uniqueness(df,"order_id"))


# orders_df = extracted_data["orders"]
# customers_df = extracted_data["customers"]
# products_df = extracted_data["products"]

# print(check_integrity(orders_df, customers_df, products_df))







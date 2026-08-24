from config import VALIDITY_RULES




def check_completeness(df, required_cols):
    null_rows = df[required_cols].isnull().any(axis = 1)
    failed_rows = null_rows.sum()

    return {
        "check" : "completeness",
        "passed" : failed_rows == 0,
        "failed_rows" : int(failed_rows),
        "details" : f"{failed_rows} rows contain null values"
    }


def check_uniqueness(df, key_cols):
    duplicate_rows = df[key_cols].duplicated().sum()

    return {
        "check" : "uniqueness",
        "passed" : duplicate_rows == 0,
        "failed_rows" : int(duplicate_rows),
        "details" : f"{duplicate_rows} duplicate {key_cols} values found"
    }


def check_validity(df, table_name):

    rules = VALIDITY_RULES[table_name]
    failed_rows = 0

    for column, rule in rules.items():

        if rule == "positive":
            invalid = df[column] <= 0

        elif rule == "non_negative":
            invalid = df[column] < 0

        else:
            raise ValueError(f"Unknown validity rule : {rule}") 
        
        # count = invalid.sum()
        failed_rows += invalid.sum()

        # if count > 0:
        #     details[column] = int(count)

    return {
        "check" : "validity",
        "passed" : failed_rows == 0,
        "failed_rows" : int(failed_rows),
        "details" : f"{failed_rows} invalid values found in {column}"
    }

def check_integrity(orders_df,customers_df,products_df):

    invalid_orders = orders_df[
        ~orders_df["customer_id"].isin(customers_df["customer_id"])
        | ~orders_df["product_id"].isin(products_df["product_id"])
        ]

    failed_rows = len(invalid_orders)

    return {
        "check" : "integrity",
        "passed" : failed_rows == 0,
        "failed_rows" : int(failed_rows),
        "details" : f"{failed_rows} orders contain invalid foreign keys"
        }

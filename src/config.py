ALLOWED_TABLES = {"customers", "products", "orders"}


VALIDITY_RULES = { 

    "products": { 
        "product_id": "positive", 
        "price": "non_negative", 
        "stock_quantity": 
        "non_negative", 
        }, 

    "orders": { 
        "order_id": "positive", 
        "customer_id": "positive", 
        "product_id": "positive", 
        "quantity": "positive", 
        },

    "customers": { 
        "customer_id": "positive"
        }
    }

INCREMENTAL_COLUMNS = {
    "orders": "last_modified_date",
    "customers": "last_modified_date",
    "products": "last_modified_date"
}
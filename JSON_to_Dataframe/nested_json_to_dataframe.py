# nested_json_to_dataframe.py
import pandas as pd
import json

# ----- Load JSON -----
# Example nested JSON (replace with your own or load from file)
data = {
    "customers": [
        {
            "id": 101,
            "name": {"first": "Asha", "last": "Kumar"},
            "contacts": [
                {"type": "email", "value": "asha@example.com"},
                {"type": "phone", "value": "+91-90000-11111"},
            ],
            "orders": [
                {
                    "order_id": "O-9001",
                    "total": 1299.5,
                    "items": [
                        {"sku": "MOB-01", "qty": 1, "price": 999.5},
                        {"sku": "CASE-05", "qty": 1, "price": 300.0},
                    ],
                }
            ],
        },
        {
            "id": 102,
            "name": {"first": "Raj", "last": "Singh"},
            "contacts": [{"type": "email", "value": "raj@example.com"}],
            "orders": [],
        },
    ]
}

# ----- Convert JSON to DataFrames -----

# Customers
customers_df = pd.json_normalize(
    data["customers"], sep="."
)

# Contacts (with customer id)
contacts_df = pd.json_normalize(
    data,
    record_path=["customers", "contacts"],
    meta=[["customers", "id"]],
    sep="."
).rename(columns={"customers.id": "customer_id"})

# Orders (with customer id)
orders_df = pd.json_normalize(
    data,
    record_path=["customers", "orders"],
    meta=[["customers", "id"]],
    sep="."
).rename(columns={"customers.id": "customer_id"})

# Order items (with order_id + customer id)
items_df = pd.json_normalize(
    data,
    record_path=["customers", "orders", "items"],
    meta=[["customers", "id"], ["customers", "orders", "order_id"]],
    sep="."
).rename(columns={"customers.id": "customer_id",
                  "customers.orders.order_id": "order_id"})

# ----- Show results -----
print("\nCustomers:\n", customers_df)
print("\nContacts:\n", contacts_df)
print("\nOrders:\n", orders_df)
print("\nOrder Items:\n", items_df)

# ----- (Optional) Save to CSV -----
customers_df.to_csv("customers.csv", index=False)
contacts_df.to_csv("contacts.csv", index=False)
orders_df.to_csv("orders.csv", index=False)
items_df.to_csv("order_items.csv", index=False)

print("\nCSV files saved successfully!")

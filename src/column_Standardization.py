import re
COLUMN_MAPPING = {
    "Order_ID": ["order_id", "OrderID", "order number", "invoice_id"],
    "Order_Date": ["order_date", "OrderDate", "date", "purchase_date"],
    "Customer_ID": ["customer_id", "CustomerID", "client_id", "buyer_id"],
    "Customer_Name": ["customer_name", "CustomerName", "client_name"],
    "City": ["city", "customer_city", "location"],
    "State": ["state", "province", "customer_state"],
    "Region": ["region", "zone", "area"],
    "Product": ["product", "product_name", "item", "item_name"],
    "Category": ["category", "product_category", "product_type"],
    "Quantity": ["quantity", "qty", "units_sold", "order_quantity"],
    "Unit_Price": ["unit_price", "price", "selling_price", "item_price"],
    "Discount_Percent": ["discount_percent", "discount", "discount_percentage"],
    "Order_Amount": ["order_amount", "sales", "revenue", "total_amount"],
    "Payment_Method": ["payment_method", "payment_type", "payment"],
    "Order_Status": ["order_status", "status", "delivery_status"],
    "Delivery_Date": ["delivery_date", "delivered_date"],
    "Delivery_Days": ["delivery_days", "shipping_days", "days_to_deliver"],
    "Return_Date": ["return_date", "returned_date"]
}
def normalize_column_name(column):
    column = str(column).strip().lower()
    column = re.sub(r"[^a-z0-9]", "", column)
    return column
def standardize_columns(df):
    df = df.copy()
    normalized_mapping = {}
    for standard_name, alternatives in COLUMN_MAPPING.items():
        all_names = [standard_name] + alternatives
        for name in all_names:
            normalized_mapping[normalize_column_name(name)] = standard_name
    rename_columns = {}
    for column in df.columns:
        normalized_name = normalize_column_name(column)
        if normalized_name in normalized_mapping:
            rename_columns[column] = normalized_mapping[normalized_name]
    mapped_names = list(rename_columns.values())
    duplicates = [name for name in set(mapped_names) if mapped_names.count(name) > 1]
    if duplicates:
        raise ValueError(f"Multiple uploaded columns map to the same standard column: {duplicates}")
    df = df.rename(columns=rename_columns)
    return df

REQUIRED_COLUMNS = {
    "Overall Sales": ["Order_ID", "Order_Amount", "Customer_ID","Quantity", "Unit_Price","Order_Status"],
    "Monthly Sales": ["Order_Date", "Order_ID", "Order_Amount", "Quantity"],
    "Geographical": ["State", "City", "Region", "Order_ID", "Order_Amount"],
    "Product Analysis": ["Product", "Category", "Order_ID","Order_Amount", "Quantity"],
    "Customer Analysis": ["Customer_ID", "Customer_Name", "Order_ID","Order_Amount", "Quantity"],
    "Order Status Analysis": ["Order_ID", "Order_Status"],
    "Delivery Duration Analysis": ["Order_ID", "Order_Status", "Order_Date","Delivery_Date", "Delivery_Days"],
    "Payment Analysis": ["Payment_Method", "Order_ID", "Order_Amount", "Quantity"],
    "Discount Analysis": ["Quantity", "Unit_Price", "Order_Amount","Discount_Percent", "Product", "Category"]
}
def validate_columns(df):
    available_columns = set(df.columns)
    all_required_columns = set(col for columns in REQUIRED_COLUMNS.values() for col in columns)
    missing_standard_columns = sorted(
    all_required_columns - available_columns
)
    validation_result = {}
    for module, required_columns in REQUIRED_COLUMNS.items():
        missing_columns = [col for col in required_columns if col not in available_columns]
        validation_result[module] = {"Status": "Ready" if not missing_columns else "Unavailable","Missing Columns": missing_columns}
    standard_columns = set(COLUMN_MAPPING.keys())
    extra_columns = [
    col for col in df.columns
    if col not in standard_columns
]
    return {
        "Module Validation": validation_result,
        "Extra Columns": extra_columns,
        "Missing Standard Columns": missing_standard_columns
    }

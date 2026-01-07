import uuid
from datetime import date

def generate_id(prefix: str, length: int = 3):
    return f"{prefix}{str(uuid.uuid4().int)[:length]}"

def today():
    return date.today().isoformat()


def create_supplier(data: dict) -> dict:
    """
    Create a new supplier.
    Reads: Supplier
    Writes: Supplier
    """
    required = ["name", "contact_email", "city", "country"]
    for field in required:
        if field not in data:
            return {"error": f"Missing field: {field}"}

    supplier_id = generate_id("SUP")

    return {
        "supplier_id": supplier_id,
        "status": "created",
        "data_written": "Supplier"
    }


def create_product(data: dict) -> dict:
    """
    Create a new product.
    Reads: Supplier
    Writes: Product
    """
    required = ["name", "supplier_id", "unit_price"]
    for field in required:
        if field not in data:
            return {"error": f"Missing field: {field}"}

    product_id = generate_id("PRO")

    return {
        "product_id": product_id,
        "status": "created",
        "data_written": "Product"
    }


def update_product_price(data: dict) -> dict:
    """
    Update product price.
    Reads: Product
    Writes: Product
    """
    if "product_id" not in data or "unit_price" not in data:
        return {"error": "product_id and unit_price required"}

    return {
        "product_id": data["product_id"],
        "status": "price_updated"
    }


def create_purchase_order(data: dict) -> dict:
    """
    Create a purchase order.
    Reads: Supplier
    Writes: PurchaseOrder
    """
    if "supplier_id" not in data:
        return {"error": "supplier_id required"}

    po_id = generate_id("PO")

    return {
        "purchase_order_id": po_id,
        "order_date": today(),
        "status": "CREATED"
    }


def add_purchase_order_items(data: dict) -> dict:
    """
    Add items to a purchase order.
    Reads: Product
    Writes: PurchaseOrderItem
    """
    if "purchase_order_id" not in data or "items" not in data:
        return {"error": "purchase_order_id and items required"}

    return {
        "purchase_order_id": data["purchase_order_id"],
        "items_added": len(data["items"])
    }


def receive_purchase_order(data: dict) -> dict:
    """
    Mark purchase order as received.
    Reads: PurchaseOrder
    Writes: PurchaseOrder
    """
    if "purchase_order_id" not in data:
        return {"error": "purchase_order_id required"}

    return {
        "purchase_order_id": data["purchase_order_id"],
        "status": "RECEIVED"
    }


def register_customer(data: dict) -> dict:
    """
    Register a new customer.
    Reads: User
    Writes: User
    """
    if "email" not in data:
        return {"error": "email required"}

    user_id = generate_id("USR")

    return {
        "user_id": user_id,
        "status": "registered"
    }


def create_sales_order(data: dict) -> dict:
    """
    Create a sales order.
    Reads: User
    Writes: SalesOrder
    """
    if "user_id" not in data:
        return {"error": "user_id required"}

    so_id = generate_id("SO")

    return {
        "sales_order_id": so_id,
        "order_date": today(),
        "status": "PLACED"
    }


def add_sales_order_items(data: dict) -> dict:
    """
    Add items to sales order.
    Reads: Product
    Writes: SalesOrderItem
    """
    if "sales_order_id" not in data or "items" not in data:
        return {"error": "sales_order_id and items required"}

    return {
        "sales_order_id": data["sales_order_id"],
        "items_added": len(data["items"])
    }


def process_payment(data: dict) -> dict:
    """
    Process payment for sales order.
    Reads: SalesOrder
    Writes: SalesOrder
    """
    if "sales_order_id" not in data:
        return {"error": "sales_order_id required"}

    return {
        "sales_order_id": data["sales_order_id"],
        "status": "PAID"
    }


def cancel_sales_order(data: dict) -> dict:
    """
    Cancel sales order.
    Reads: SalesOrder
    Writes: SalesOrder
    """
    if "sales_order_id" not in data or "reason" not in data:
        return {"error": "sales_order_id and reason required"}

    return {
        "sales_order_id": data["sales_order_id"],
        "status": "CANCELLED"
    }


def create_shipping_record(data: dict) -> dict:
    """
    Create shipping record.
    Reads: SalesOrder
    Writes: Shipping
    """
    if "sales_order_id" not in data:
        return {"error": "sales_order_id required"}

    ship_id = generate_id("SHP")

    return {
        "shipping_id": ship_id,
        "status": "PENDING"
    }


def update_shipping_status(data: dict) -> dict:
    """
    Update shipping status.
    Reads: Shipping
    Writes: Shipping
    """
    if "shipping_id" not in data or "status" not in data:
        return {"error": "shipping_id and status required"}

    return {
        "shipping_id": data["shipping_id"],
        "status": data["status"]
    }


def get_order_status(data: dict) -> dict:
    """
    Get order and shipping status.
    Reads: SalesOrder, Shipping
    Writes: None
    """
    if "sales_order_id" not in data:
        return {"error": "sales_order_id required"}

    return {
        "sales_order_id": data["sales_order_id"],
        "order_status": "SHIPPED",
        "shipping_status": "IN_TRANSIT"
    }

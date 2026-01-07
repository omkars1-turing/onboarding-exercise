import sys
import json
from pathlib import Path

# -----------------------------
# Ensure repo root is on PYTHONPATH
# -----------------------------
ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# -----------------------------
# Load JSON seed data
# -----------------------------

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    with open(DATA_DIR / filename, "r", encoding="utf-8") as f:
        return json.load(f)


def load_initial_data():
    return {
        "users": load_json("users.json"),
        "suppliers": load_json("suppliers.json"),
        "products": load_json("products.json"),
        "purchase_orders": load_json("purchase_orders.json"),
        "purchase_order_items": load_json("purchase_order_items.json"),
        "sales_orders": load_json("sales_orders.json"),
        "sales_order_items": load_json("sales_order_items.json"),
        "shipping": load_json("shipping.json"),
    }


# -----------------------------
# Import tools
# -----------------------------

from envs.retail.tools.interface.create_sales_order import CreateSalesOrder
from envs.retail.tools.interface.add_sales_order_item import AddSalesOrderItem
from envs.retail.tools.interface.cancel_sales_order import CancelSalesOrder
from envs.retail.tools.interface.create_purchase_order import CreatePurchaseOrder
from envs.retail.tools.interface.receive_purchase_order import ReceivePurchaseOrder
from envs.retail.tools.interface.update_shipping_status import UpdateShippingStatus
from envs.retail.tools.interface.complete_sales_order import CompleteSalesOrder
from envs.retail.tools.interface.ship_order import ShipOrder



# -----------------------------
# Local test execution
# -----------------------------

def main():
    print("\n=== Loading Retail Environment Data ===")
    data = load_initial_data()

    print("\n=== Initial State Loaded ===")
    print(f"Users: {len(data['users'])}")
    print(f"Products: {len(data['products'])}")
    print(f"Sales Orders: {len(data['sales_orders'])}")

    # ------------------------------------------------
    # 1. Create Sales Order
    # ------------------------------------------------
    print("\n--- Creating Sales Order ---")
    result = CreateSalesOrder.invoke(
        data=data,
        user_id="USR001",
        payment_method="CARD"
    )
    print(result)

    new_sales_order_id = json.loads(result)["sales_order_id"]

    # ------------------------------------------------
    # 2. Add Item to Sales Order
    # ------------------------------------------------
    print("\n--- Adding Item to Sales Order ---")
    result = AddSalesOrderItem.invoke(
        data=data,
        sales_order_id=new_sales_order_id,
        product_id="PRD001",
        quantity=1
    )
    print(result)

    # ------------------------------------------------
    # 3. Ship Sales Order
    # ------------------------------------------------
    print("\n--- Shipping Sales Order ---")
    result = ShipOrder.invoke(
        data=data,
        sales_order_id=new_sales_order_id,
        method="Standard",
        tracking_number="TRK1003"
    )
    print(result)

    shipping_id = json.loads(result)["shipping_id"]

    # ------------------------------------------------
    # 4. Update Shipping Status
    # ------------------------------------------------
    print("\n--- Updating Shipping Status ---")
    result = UpdateShippingStatus.invoke(
        data=data,
        shipping_id=shipping_id,
        status="delivered"
    )
    print(result)

    # ------------------------------------------------
    # 5. Complete Sales Order
    # ------------------------------------------------
    print("\n--- Completing Sales Order ---")
    result = CompleteSalesOrder.invoke(
        data=data,
        sales_order_id=new_sales_order_id
    )
    print(result)

    print("\n=== Final State Summary ===")
    print(f"Sales Orders: {len(data['sales_orders'])}")
    print(f"Sales Order Items: {len(data['sales_order_items'])}")
    print(f"Shipping Records: {len(data['shipping'])}")

    print("\n=== Local Test Completed Successfully ===")


if __name__ == "__main__":
    main()

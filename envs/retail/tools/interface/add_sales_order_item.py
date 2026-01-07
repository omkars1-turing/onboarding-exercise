import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class AddSalesOrderItem(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        product_id: str,
        quantity: int
    ) -> str:

        sales_orders = data.get("sales_orders", {})
        products = data.get("products", {})
        items = data.get("sales_order_items", {})

        if sales_order_id not in sales_orders:
            raise ValueError("Sales order not found")

        if product_id not in products:
            raise ValueError("Product not found")

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        def generate_id(table, prefix="SOI", width=3):
            if not table:
                return f"{prefix}{'1'.zfill(width)}"

            existing_ids = [
                int(k.replace(prefix, ""))
                for k in table.keys()
                if k.startswith(prefix)
            ]

            next_id = max(existing_ids) + 1
            return f"{prefix}{str(next_id).zfill(width)}"

        item_id = generate_id(items)

        new_item = {
            "so_item_id": item_id,
            "sales_order_id": sales_order_id,
            "product_id": product_id,
            "quantity": quantity
        }

        items[item_id] = new_item
        return json.dumps(new_item)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "add_sales_order_item",
                "description": "Add an item to a sales order",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "product_id": {"type": "string"},
                        "quantity": {"type": "integer"}
                    },
                    "required": ["sales_order_id", "product_id", "quantity"]
                }
            }
        }

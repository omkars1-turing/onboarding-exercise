import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class ShipOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        method: str,
        tracking_number: str
    ) -> str:

        sales_orders = data.get("sales_orders", {})
        shipping = data.get("shipping", {})

        if sales_order_id not in sales_orders:
            raise ValueError("Sales order not found")

        def generate_id(table, prefix="SHP", width=3):
            if not table:
                return f"{prefix}{'1'.zfill(width)}"

            existing_ids = [
                int(k.replace(prefix, ""))
                for k in table.keys()
                if k.startswith(prefix)
            ]

            next_id = max(existing_ids) + 1
            return f"{prefix}{str(next_id).zfill(width)}"

        shipping_id = generate_id(shipping)

        new_shipping = {
            "shipping_id": shipping_id,
            "sales_order_id": sales_order_id,
            "method": method,
            "tracking_number": tracking_number,
            "status": "shipped",
            "estimate_deliver_date": "2025-10-05",
            "real_deliver_date": None
        }

        shipping[shipping_id] = new_shipping
        sales_orders[sales_order_id]["status"] = "shipped"

        return json.dumps(new_shipping)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "ship_order",
                "description": "Ship a sales order",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "method": {"type": "string"},
                        "tracking_number": {"type": "string"}
                    },
                    "required": ["sales_order_id", "method", "tracking_number"]
                }
            }
        }

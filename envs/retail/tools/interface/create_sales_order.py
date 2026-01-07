import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool

class CreateSalesOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        payment_method: str
    ) -> str:

        users = data.get("users", {})
        sales_orders = data.get("sales_orders", {})

        if user_id not in users:
            raise ValueError(f"User {user_id} not found")

        def generate_id(table, prefix="SO", width=3):
            if not table:
                return f"{prefix}{'1'.zfill(width)}"

            existing_ids = [
                int(k.replace(prefix, ""))
                for k in table.keys()
                if k.startswith(prefix)
            ]

            next_id = max(existing_ids) + 1
            return f"{prefix}{str(next_id).zfill(width)}"

        order_id = generate_id(sales_orders)

        new_order = {
            "sales_order_id": order_id,
            "user_id": user_id,
            "order_date": "2025-10-01",
            "status": "created",
            "payment_method": payment_method,
            "cancel_reason": None
        }

        sales_orders[order_id] = new_order
        return json.dumps(new_order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_sales_order",
                "description": "Create a new sales order for a customer",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"},
                        "payment_method": {"type": "string"}
                    },
                    "required": ["user_id", "payment_method"]
                }
            }
        }

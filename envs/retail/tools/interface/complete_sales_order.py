import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class CompleteSalesOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str
    ) -> str:

        sales_orders = data.get("sales_orders", {})
        shipping = data.get("shipping", {})

        if sales_order_id not in sales_orders:
            raise ValueError("Sales order not found")

        # Ensure shipment delivered
        delivered = any(
            s.get("sales_order_id") == sales_order_id and s.get("status") == "delivered"
            for s in shipping.values()
        )

        if not delivered:
            raise ValueError("Order cannot be completed before delivery")

        order = sales_orders[sales_order_id]
        order["status"] = "completed"

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "complete_sales_order",
                "description": "Mark a sales order as completed after delivery",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"}
                    },
                    "required": ["sales_order_id"]
                }
            }
        }

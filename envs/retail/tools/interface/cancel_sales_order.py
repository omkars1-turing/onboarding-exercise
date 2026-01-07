import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class CancelSalesOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        sales_order_id: str,
        cancel_reason: str
    ) -> str:

        sales_orders = data.get("sales_orders", {})

        if sales_order_id not in sales_orders:
            raise ValueError("Sales order not found")

        order = sales_orders[sales_order_id]

        if order["status"] in ["shipped", "completed"]:
            raise ValueError("Cannot cancel shipped/completed orders")

        order["status"] = "cancelled"
        order["cancel_reason"] = cancel_reason

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "cancel_sales_order",
                "description": "Cancel a sales order",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "sales_order_id": {"type": "string"},
                        "cancel_reason": {"type": "string"}
                    },
                    "required": ["sales_order_id", "cancel_reason"]
                }
            }
        }

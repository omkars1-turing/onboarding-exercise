import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class ReceivePurchaseOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        purchase_order_id: str
    ) -> str:

        purchase_orders = data.get("purchase_orders", {})

        if purchase_order_id not in purchase_orders:
            raise ValueError("Purchase order not found")

        po = purchase_orders[purchase_order_id]

        if po["status"] != "created":
            raise ValueError("Only created purchase orders can be received")

        po["status"] = "received"
        return json.dumps(po)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "receive_purchase_order",
                "description": "Mark a purchase order as received",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "purchase_order_id": {"type": "string"}
                    },
                    "required": ["purchase_order_id"]
                }
            }
        }

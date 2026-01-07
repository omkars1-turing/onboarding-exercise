import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class UpdateShippingStatus(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        shipping_id: str,
        status: str
    ) -> str:

        shipping = data.get("shipping", {})

        if shipping_id not in shipping:
            raise ValueError("Shipping record not found")

        valid_statuses = ["shipped", "in_transit", "delivered", "delayed"]
        if status not in valid_statuses:
            raise ValueError(f"Invalid status: {status}")

        record = shipping[shipping_id]
        record["status"] = status

        if status == "delivered":
            record["real_deliver_date"] = "2025-10-06"

        return json.dumps(record)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_shipping_status",
                "description": "Update the status of a shipment",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "shipping_id": {"type": "string"},
                        "status": {
                            "type": "string",
                            "enum": ["shipped", "in_transit", "delivered", "delayed"]
                        }
                    },
                    "required": ["shipping_id", "status"]
                }
            }
        }

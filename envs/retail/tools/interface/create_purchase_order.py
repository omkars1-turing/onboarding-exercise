import json
from typing import Any, Dict
from envs.retail.tools.interface.tools import Tool


class CreatePurchaseOrder(Tool):

    @staticmethod
    def invoke(
        data: Dict[str, Any],
        supplier_id: str
    ) -> str:

        suppliers = data.get("suppliers", {})
        purchase_orders = data.get("purchase_orders", {})

        if supplier_id not in suppliers:
            raise ValueError(f"Supplier {supplier_id} not found")

        def generate_id(table):
            return str(max(map(int, table.keys()), default=0) + 1)

        po_id = generate_id(purchase_orders)

        new_po = {
            "purchase_order_id": po_id,
            "supplier_id": supplier_id,
            "order_date": "2025-10-01",
            "status": "created"
        }

        purchase_orders[po_id] = new_po
        return json.dumps(new_po)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "create_purchase_order",
                "description": "Create a purchase order for a supplier",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "supplier_id": {"type": "string"}
                    },
                    "required": ["supplier_id"]
                }
            }
        }

# SOP 03 – Purchase Order Creation

## Purpose

To place a purchase order with a supplier for inventory replenishment.

## Trigger

Inventory levels fall below reorder thresholds.

## Input Data

- Supplier ID
- List of products
- Quantities and unit costs

## Process Steps

1. Create a new purchase order with status CREATED.
2. Add purchase order items for each product.
3. Send the purchase order to the supplier.

## Data Stores Involved

- PurchaseOrder
- PurchaseOrderItem
- Supplier
- Product

## Output Data

- Purchase order and associated items created.

## Failure Scenarios

- Invalid supplier or product IDs.
- Invalid quantity or unit cost.

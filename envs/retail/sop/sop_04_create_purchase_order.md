# SOP 04 – Create Purchase Order

## Purpose

Create a purchase order for a supplier.

## Actor

Inventory Management System

## Preconditions

- Supplier exists

## Tool Used

`create_purchase_order`

## Procedure

1. Validate supplier exists.
2. Create purchase order with status `created`.

## Data Stores

- suppliers (read)
- purchase_orders (write)

## Postconditions

- Purchase order created.

## Failure Conditions

- Supplier not found.

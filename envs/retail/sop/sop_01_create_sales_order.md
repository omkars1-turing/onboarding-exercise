# SOP 01 – Create Sales Order

## Purpose

Create a new sales order for an existing customer.

## Actor

Order Management System

## Preconditions

- Customer exists in the system

## Tool Used

`create_sales_order`

## Procedure

1. Validate customer existence.
2. Generate a new sales order ID.
3. Set order status to `created`.
4. Persist sales order record.

## Data Stores

- users (read)
- sales_orders (write)

## Postconditions

- Sales order is created and ready for item addition.

## Failure Conditions

- Customer not found.

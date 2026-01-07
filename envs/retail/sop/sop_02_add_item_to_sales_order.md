# SOP 02 – Add Item to Sales Order

## Purpose

Add a product item to an existing sales order.

## Actor

Order Management System

## Preconditions

- Sales order exists
- Product exists

## Tool Used

`add_sales_order_item`

## Procedure

1. Validate sales order exists.
2. Validate product exists.
3. Validate quantity > 0.
4. Create sales order item record.

## Data Stores

- sales_orders (read)
- products (read)
- sales_order_items (write)

## Postconditions

- Item is added to the sales order.

## Failure Conditions

- Invalid order, product, or quantity.

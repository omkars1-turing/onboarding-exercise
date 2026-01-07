# SOP 06 – Ship Sales Order

## Purpose

Ship a customer sales order.

## Actor

Fulfillment System

## Preconditions

- Sales order exists
- Order is not cancelled

## Tool Used

`ship_order`

## Procedure

1. Validate sales order exists.
2. Create shipping record.
3. Update order status to `shipped`.

## Data Stores

- sales_orders (write)
- shipping (write)

## Postconditions

- Shipment initiated.

## Failure Conditions

- Sales order not found.

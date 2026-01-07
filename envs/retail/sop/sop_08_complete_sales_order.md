# SOP 08 – Complete Sales Order

## Purpose

Complete a sales order after successful delivery.

## Actor

Order Management System

## Preconditions

- Sales order exists
- Shipment status is `delivered`

## Tool Used

`complete_sales_order`

## Procedure

1. Verify shipment delivered.
2. Update order status to `completed`.

## Data Stores

- shipping (read)
- sales_orders (write)

## Postconditions

- Order lifecycle complete.

## Failure Conditions

- Shipment not delivered.

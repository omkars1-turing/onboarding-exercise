# SOP 03 – Cancel Sales Order

## Purpose

Cancel a sales order before shipment.

## Actor

Customer Support System

## Preconditions

- Sales order exists
- Order is not shipped or completed

## Tool Used

`cancel_sales_order`

## Procedure

1. Validate order exists.
2. Validate order status.
3. Update status to `cancelled`.
4. Record cancel reason.

## Data Stores

- sales_orders (write)

## Postconditions

- Sales order is cancelled.

## Failure Conditions

- Order already shipped or completed.

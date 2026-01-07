# SOP 05 – Receive Purchase Order

## Purpose

Mark a purchase order as received.

## Actor

Warehouse System

## Preconditions

- Purchase order exists
- Status is `created`

## Tool Used

`receive_purchase_order`

## Procedure

1. Validate purchase order exists.
2. Update status to `received`.

## Data Stores

- purchase_orders (write)

## Postconditions

- Inventory receipt confirmed.

## Failure Conditions

- Purchase order in invalid state.

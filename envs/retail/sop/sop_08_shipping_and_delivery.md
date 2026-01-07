# SOP 08 – Shipping and Delivery

## Purpose

To manage shipping and delivery of sales orders.

## Trigger

Sales order payment is completed.

## Input Data

- Sales order ID
- Shipping address
- Shipping method

## Process Steps

1. Create a shipping record.
2. Assign tracking number and delivery estimate.
3. Update shipping status as order progresses.
4. Record actual delivery date upon completion.

## Data Stores Involved

- Shipping
- SalesOrder

## Output Data

- Shipping status updated.

## Failure Scenarios

- Invalid sales order ID.
- Delivery delays or returns.

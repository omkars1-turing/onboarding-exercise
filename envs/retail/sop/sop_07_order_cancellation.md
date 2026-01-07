# SOP 07 – Order Cancellation

## Purpose

To cancel an existing sales order.

## Trigger

Customer or support team requests cancellation.

## Input Data

- Sales order ID
- Cancellation reason

## Process Steps

1. Verify sales order status allows cancellation.
2. Update sales order status to CANCELLED.
3. Record cancellation reason.

## Data Stores Involved

- SalesOrder

## Output Data

- Sales order cancelled.

## Failure Scenarios

- Order already shipped or delivered.
- Invalid sales order ID.

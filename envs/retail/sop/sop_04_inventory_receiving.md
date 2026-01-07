# SOP 04 – Inventory Receiving

## Purpose

To record the receipt of goods from a supplier against a purchase order.

## Trigger

Supplier delivers ordered products.

## Input Data

- Purchase order ID
- Received quantities

## Process Steps

1. Verify purchase order exists and is not cancelled.
2. Update purchase order status to RECEIVED.
3. Confirm received quantities match ordered quantities.

## Data Stores Involved

- PurchaseOrder
- PurchaseOrderItem

## Output Data

- Purchase order marked as received.

## Failure Scenarios

- Purchase order not found.
- Quantity mismatch.

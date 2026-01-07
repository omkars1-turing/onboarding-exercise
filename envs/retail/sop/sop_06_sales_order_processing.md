# SOP 06 – Sales Order Processing

## Purpose

To process customer orders for products.

## Trigger

A customer places an order.

## Input Data

- User ID
- List of products and quantities
- Payment method

## Process Steps

1. Create a sales order with status PLACED.
2. Add sales order items.
3. Process payment and update order status to PAID.
4. Initiate shipping.

## Data Stores Involved

- SalesOrder
- SalesOrderItem
- User
- Product
- Shipping

## Output Data

- Sales order created and payment recorded.

## Failure Scenarios

- Invalid user or product IDs.
- Payment failure.

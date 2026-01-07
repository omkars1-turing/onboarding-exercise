# SOP 02 – Product Catalog Management

## Purpose

To create and maintain products offered for sale in the retail system.

## Trigger

A supplier introduces a new product or updates an existing product.

## Input Data

- Product name
- Description
- Supplier ID
- Unit price

## Process Steps

1. Validate supplier existence.
2. Create or update product information.
3. Associate the product with the supplier.

## Data Stores Involved

- Product
- Supplier

## Output Data

- Product record created or updated.

## Failure Scenarios

- Invalid supplier ID.
- Invalid pricing information.

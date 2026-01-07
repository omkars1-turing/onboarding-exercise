# SOP 07 – Update Shipping Status

## Purpose

Track shipping progress.

## Actor

Logistics System

## Preconditions

- Shipping record exists

## Tool Used

`update_shipping_status`

## Procedure

1. Validate shipping record exists.
2. Update shipment status.
3. Record delivery date if delivered.

## Data Stores

- shipping (write)

## Postconditions

- Shipping status updated.

## Failure Conditions

- Invalid shipping ID or status.

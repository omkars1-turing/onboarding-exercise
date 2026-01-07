# DFD – SOP 06: Ship Sales Order

## Actor

Fulfillment System

## Process

ship_order

## Data Flow

Fulfillment → Shipment Request → ship_order

## Data Stores

- sales_orders (READ/WRITE)
- shipping (WRITE)

## Description

Ships a sales order and creates a shipping record.

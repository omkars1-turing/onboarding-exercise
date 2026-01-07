# DFD – SOP 02: Add Item to Sales Order

## Actor

Order Management System

## Process

add_sales_order_item

## Data Flow

Order Management System → Item Details → add_sales_order_item

## Data Stores

- sales_orders (READ)
- products (READ)
- sales_order_items (WRITE)

## Description

Adds product items to an existing sales order.

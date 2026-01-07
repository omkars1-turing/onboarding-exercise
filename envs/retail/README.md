
# Retail Domain – Onboarding Exercise

## Overview

This repository implements a **Retail domain experimental environment** as part of the onboarding exercise.

It follows the **amazon-tau-bench-tasks** structure and demonstrates:

* A normalized retail database schema
* Business SOPs derived from the schema
* Tool interfaces that mutate in-memory JSON state
* Clear data flow and governance policies

The environment is  **deterministic, stateless, and file-based** , with no external database dependency.

---

## Domain Scope

The retail domain covers the following core business areas:

* Supplier onboarding
* Product catalog management
* Purchase order creation and receiving
* Customer registration
* Sales order processing
* Order cancellation
* Shipping and delivery tracking

---

## Folder Structure

envs/retail/
├── data/
│   ├── users.json
│   ├── suppliers.json
│   ├── products.json
│   ├── purchase_orders.json
│   ├── purchase_order_items.json
│   ├── sales_orders.json
│   ├── sales_order_items.json
│   └── shipping.json
│
├── `<span>`schema `<span>`/
│   └── `<span>`schema `<span>`.`<span>`sql `<span>`
│
├── erd/
│   └── retail_erd.dbml
│
├── sop/
│   ├── sop_01_create_sales_order.md
│   ├── sop_02_add_item_to_sales_order.md
│   ├── sop_03_cancel_sales_order.md
│   ├── sop_04_create_purchase_order.md
│   ├── sop_05_receive_purchase_order.md
│   ├── sop_06_ship_sales_order.md
│   ├── sop_07_update_shipping_status.md
│   └── sop_08_complete_sales_order.md
│
├── dfd/
│   ├── dfd_sop_01_create_sales_order.md
│   ├── dfd_sop_02_add_item_to_sales_order.md
│   ├── dfd_sop_03_cancel_sales_order.md
│   ├── dfd_sop_04_create_purchase_order.md
│   ├── dfd_sop_05_receive_purchase_order.md
│   ├── dfd_sop_06_ship_sales_order.md
│   ├── dfd_sop_07_update_shipping_status.md
│   └── dfd_sop_08_complete_sales_order.md
│
├── tools/
│   └── interface/
│       ├── create_sales_order.py
│       ├── add_sales_order_item.py
│       ├── cancel_sales_order.py
│       ├── create_purchase_order.py
│       ├── receive_purchase_order.py
│       ├── ship_sales_order.py
│       ├── update_shipping_status.py
│       └── complete_sales_order.py
├── tool_inventory.xlsx
 |
├── policies/
│   └── `<span>`policy `<span>`.md
│

└── run_local_test.py

---

## Database Schema

* The database schema is defined in `schema/schema.sql`
* It consists of  **8 normalized tables** :
  * Supplier
  * Product
  * User
  * PurchaseOrder
  * PurchaseOrderItem
  * SalesOrder
  * SalesOrderItem
  * Shipping

An ERD has been created using dbdiagram.io and is stored as `retail_erd.dbml`.

The schema and ERD remain unchanged as per the onboarding requirements.

---

## Data Seeding Strategy

Seed data is stored **directly as JSON files** under `envs/retail/data/`.

Each JSON file represents an in-memory table using a **dictionary-of-dictionaries** structure,

keyed by the table’s primary key.

Example structure:

<pre class="overflow-visible! px-0!" data-start="3057" data-end="3168"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-json"><span><span>{</span><span>
  </span><span>"SO001"</span><span>:</span><span></span><span>{</span><span>
    </span><span>"sales_order_id"</span><span>:</span><span></span><span>"SO001"</span><span>,</span><span>
    </span><span>"user_id"</span><span>:</span><span></span><span>"USR001"</span><span>,</span><span>
    </span><span>"status"</span><span>:</span><span></span><span>"PLACED"</span><span>
  </span><span>}</span><span>
</span><span>}</span><span>
</span></span></code></div></div></pre>

Tools operate directly on this JSON state and  **mutate it in memory** .

No CSV loading, ORM, or database layer is used.

---

## SOPs and Data Flow Diagrams

* 8 SOPs define the business processes derived from the schema
* Each SOP has a corresponding **Data Flow Diagram (DFD)** written in markdown
* DFDs describe:
  * External actors
  * Processes
  * Data stores
  * Data movement between components

No image-based diagrams are required.

---

## Tools

* Tools are implemented using the **older Tau-Bench Tool interface**
* Located under:

<pre class="overflow-visible! px-0!" data-start="3717" data-end="3753"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>envs</span><span>/retail/</span><span>tools</span><span>/interface/</span><span>
</span></span></code></div></div></pre>

* Each tool:
  * Accepts `data: Dict[str, Any]`
  * Performs business validation
  * Mutates in-memory JSON state
  * Returns deterministic JSON output

Tools map one-to-one with SOPs and are listed in `tool_inventory.xlsx`.

---

## Policy

The `policies/policy.md` document governs:

* Tool usage rules
* Data mutation constraints
* SOP alignment
* Error handling expectations

This ensures consistent, auditable tool behavior.

---

## Local Testing

To run the local test runner:

<pre class="overflow-visible! px-0!" data-start="4240" data-end="4288"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python envs/retail/run_local_test.py
</span></span></code></div></div></pre>

The test runner:

* Loads JSON seed data
* Executes tools in sequence
* Prints resulting state changes

No external services or databases are required.

---

## Compliance Summary

| Requirement         | Status |
| ------------------- | ------ |
| Repository setup    | ✅     |
| Schema & ERD        | ✅     |
| Data seeding        | ✅     |
| SOPs (8)            | ✅     |
| Data Flow Diagrams  | ✅     |
| Tool inventory      | ✅     |
| Tool implementation | ✅     |
| Policy              | ✅     |
| Local test          | ✅     |

---

## Notes

* This repository is intended for **experimental and evaluation purposes only**
* It follows the conventions used in `amazon-tau-bench-tasks`

---

## End of Document

---

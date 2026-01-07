# SOP 01 – Supplier Onboarding

## Purpose

To onboard a new supplier into the retail system so that products and purchase orders can be associated with them.

## Trigger

A new supplier is approved by the procurement team.

## Input Data

- Supplier name
- Contact email
- Address details

## Process Steps

1. Validate that the supplier does not already exist.
2. Create a new supplier record with a unique supplier ID.
3. Store supplier contact and address details.

## Data Stores Involved

- Supplier

## Output Data

- New supplier record created.

## Failure Scenarios

- Duplicate supplier detected.
- Missing mandatory supplier information.

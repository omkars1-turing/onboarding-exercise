# SOP 05 – Customer Registration

## Purpose

To register a new customer in the retail system.

## Trigger

A customer signs up on the platform.

## Input Data

- Customer name
- Email
- Address details

## Process Steps

1. Validate that the email is unique.
2. Create a new user record.
3. Store customer contact and address details.

## Data Stores Involved

- User

## Output Data

- New customer account created.

## Failure Scenarios

- Duplicate email detected.
- Missing required customer details.

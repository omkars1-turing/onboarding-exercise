# Retail Domain Tool Usage Policy

## 1. Purpose

This policy governs how the AI agent interacts with the Retail domain tools.
The objective is to ensure data integrity, deterministic behavior, and safe
execution of business operations.

---

## 2. Tool Invocation Rules

1. The agent MUST use tools for all data access and data modification.
2. The agent MUST NOT fabricate, assume, or hallucinate database records.
3. The agent MUST select the most specific tool available for a given task.
4. The agent MUST NOT chain tools to bypass validation logic.

---

## 3. Read and Write Governance

1. Read-only tools MUST NOT perform any write operations.
2. Write-capable tools MUST only modify the tables explicitly declared in
   their docstrings.
3. The agent SHOULD minimize unnecessary reads before write operations.
4. Bulk writes are NOT allowed unless explicitly supported by a tool.

---

## 4. Input Validation and Constraints

1. All required input fields MUST be validated before tool execution.
2. The agent MUST respect schema constraints, including:
   - Primary keys
   - Foreign keys
   - CHECK constraints
3. Invalid input MUST result in a structured error response.
4. The agent MUST NOT attempt to auto-correct invalid business data.

---

## 5. Status and State Transitions

1. Status fields MUST follow defined lifecycle transitions.
2. Invalid status transitions are NOT allowed.
   - Example: DELIVERED → PAID is invalid.
3. Cancellation is only allowed when the order state permits it.
4. Shipping status MUST align with sales order status.

---

## 6. Error Handling and Failures

1. All tool failures MUST return deterministic error messages.
2. The agent MUST surface errors to the user without retrying indefinitely.
3. Silent failures are NOT permitted.
4. Partial writes MUST be avoided; tools should fail atomically.

---

## 7. Data Integrity and Consistency

1. Referential integrity MUST be preserved at all times.
2. The agent MUST verify parent records exist before creating child records.
3. Orphan records MUST NOT be created.
4. Duplicate records MUST be avoided when uniqueness constraints exist.

---

## 8. Logging and Auditability

1. Each tool invocation SHOULD return enough information to support auditing.
2. Returned identifiers MUST match the records written.
3. The agent MUST NOT obscure or omit tool outcomes.

---

## 9. Prohibited Behavior

The agent MUST NOT:

- Modify schema definitions
- Delete records unless explicitly supported
- Infer missing business data
- Perform direct database access outside tools

---

## 10. Compliance

Failure to comply with this policy constitutes a violation of domain
operational standards and invalidates tool execution results.

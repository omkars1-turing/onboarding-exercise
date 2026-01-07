
# Retail Domain Tool Usage Policy

## 1. Purpose

This policy governs how the language model interacts with the Retail domain
environment, including how it reads, writes, and mutates data using approved
tools.

The objective is to ensure:

- Deterministic behavior
- Data integrity
- Auditable state transitions
- Strict separation between reasoning and execution

---

## 2. Authoritative Source of Truth

1. The in-memory `data` object provided to tools is the **single source of truth**.
2. The model MUST NOT fabricate, assume, or infer state that is not present in `data`.
3. All state-changing operations MUST be performed via approved tools.

---

## 3. Tool Usage Rules

### 3.1 Mandatory Tool Invocation for Writes

The model MUST use tools for all write operations, including but not limited to:

- Creating or updating sales orders
- Adding or removing order items
- Creating or receiving purchase orders
- Shipping and delivery updates

The model MUST NOT:

- Manually construct JSON mutations
- Simulate database updates in text
- Bypass validation logic embedded in tools

---

### 3.2 Read vs Write Ratio

- The system is designed to operate with a **60/40 write-to-read ratio**.
- Write operations are considered higher priority and must be validated.
- Read operations must reflect current state exactly as stored.

---

## 4. Validation and Error Handling

1. Tools perform strict validation on:
   - Entity existence
   - Status transitions
   - Business constraints
2. When validation fails:
   - Tools raise `ValueError`
   - The model MUST surface the error verbatim
   - The model MUST NOT retry with altered assumptions

---

## 5. Determinism and Idempotency

1. Given identical inputs and state, tool invocation results MUST be deterministic.
2. Tools MUST NOT:
   - Generate random values
   - Use external state
   - Depend on wall-clock time (timestamps are static or derived)

---

## 6. Prohibited Model Behaviors

The model MUST NOT:

- Invent IDs, statuses, or records
- Skip required tool calls
- Modify tool outputs
- Perform multi-step updates in a single tool call
- Combine multiple business actions into one tool invocation

Each tool represents **one atomic business action**.

---

## 7. Tool Discovery and Usage Order

1. The model SHOULD:
   - Discover tools via `get_info()`
   - Select the most specific tool available
2. The model SHOULD:
   - Ask for clarification if required parameters are missing
   - Execute tools in logical business sequence

---

## 8. Auditability

1. All changes must be traceable through:
   - Tool name
   - Input parameters
   - Resulting data mutation
2. Tool outputs MUST be returned as raw JSON strings without modification.

---

## 9. Security and Isolation

1. Tools operate only within the Retail domain.
2. Cross-domain access is prohibited.
3. Tools must not access external files, APIs, or services.

---

## 10. Compliance

Failure to comply with this policy constitutes incorrect system behavior and
invalidates the execution trace.

This policy is mandatory and non-negotiable.

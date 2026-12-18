# Lifecycle operating model

```mermaid
flowchart TD
    A[Authoritative HR event] --> B{Validated and approved?}
    B -->|No| C[Hold and investigate]
    B -->|Yes| D{Event type}
    D -->|Joiner| E[Provision approved role]
    D -->|Mover| F[Remove incompatible rights; grant new role]
    D -->|Leaver| G[Block account; revoke sessions; remove access]
    E --> H[Reconcile directory and application access]
    F --> H
    G --> H
    H --> I{Target state verified?}
    I -->|No| J[Escalate and remediate]
    I -->|Yes| K[Document and close]
```

**Responsibility:** HR owns event accuracy; managers own business requirement; resource owners authorize sensitive access; IAM implements; security reviews exceptions; auditor evaluates retained evidence.

**Metrics:** completion by effective SLA = timely verified events / due events; failed reconciliation rate = unresolved differences / assignments examined. Denominators of zero should display N/A.

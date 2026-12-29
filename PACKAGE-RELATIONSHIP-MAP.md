# PACKAGE RELATIONSHIP MAP & COMPOSITION TOPOLOGY

> **Authority:** Ecosystem Composition Governance  

---

## 1. Package Relationships by Dimension

### Natural Dependency Stacks (Vertical Flow)
```text
Tier 0: EricksonLopez.Result (Zero Dependencies)
   │
   ▼
Tier 1: EricksonLopez.SharedKernel + DomainPrimitives (Depends on Result)
   │
   ▼
Tier 2: EricksonLopez.Mediator + Validation + Mapper (Depends on Result & Domain)
   │
   ▼
Tier 3: EricksonLopez.Transaction + Outbox + Concurrency + Dapper (Depends on Mediator & Domain)
   │
   ▼
Tier 4: EricksonLopez.MultiTenancy + Security + Resilience + Caching
   │
   ▼
Tier 6: Applications (dotnet-enterprise-api, angular-enterprise-app)
```

### Integration & Optional Satellite Packages
- `EricksonLopez.Result.AspNetCore`: Bridges `Result` to ASP.NET Core `ProblemDetails` (404, 409, 422).
- `EricksonLopez.Result.FluentValidation`: Converts `ValidationResult` to typed `Result.Failure` without reflection.
- `EricksonLopez.Mediator.FluentValidation`: Pipeline behavior enforcing pre-handler input validation.
- `EricksonLopez.Concurrency.Dapper`: Adds `ExecuteOptimisticAsync` CAS execution to Dapper connections.
- `EricksonLopez.Transaction.Mediator`: Auto-rollback transaction scope for Mediator command pipelines.
- `EricksonLopez.MultiTenancy.Dapper`: Enforces PostgreSQL `SET LOCAL app.current_tenant_id` (`is_local=true`).

### Prohibited / Incompatible Combinations
| Combination | Status | Rationale |
| :--- | :---: | :--- |
| `EricksonLopez.Mediator` + `MediatR` | `FORBIDDEN` | Redundant dispatchers, reflection overhead. `HB-ADR-006`. |
| `EricksonLopez.DapperExtensions` + `EF Core` | `FORBIDDEN` | Dual ORM confusion, connection pool fragmentation. `HB-ADR-002`. |
| `EricksonLopez.Mapper` + `AutoMapper` | `FORBIDDEN` | Dynamic reflection mapping violates Native AOT invariants. |

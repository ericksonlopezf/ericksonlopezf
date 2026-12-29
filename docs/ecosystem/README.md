# EricksonLopez Engineering Ecosystem — Technical Landing Page

> **Architecture · Domain-Driven Design · Native AOT · High-Throughput Relational Persistence**

Welcome to the technical specification and architecture guide for the **EricksonLopez** ecosystem.

---

## 1. What is EricksonLopez?

**EricksonLopez** is an enterprise-grade, modular software engineering ecosystem designed for **.NET 10 (C# 14)**, **PostgreSQL 17**, and modern web architectures.

It is engineered around **invariants, explicit contracts, and compile-time verification**, rather than frameworks or opaque runtime magic. Every library in the ecosystem adheres to non-negotiable engineering principles:

- **Explicit Over Magic**: Zero implicit usings (`<ImplicitUsings>disable</ImplicitUsings>`). No ambient reflection scanning.
- **Native AOT & Trimming Compliant**: Zero unconstrained reflection. Every model, handler, serializer, and mapper is Native AOT-ready and trimming-verified (`TreatWarningsAsErrors=true`).
- **Cryptographic Strong-Naming**: All production assemblies are strongly signed with `EricksonLopez.snk`.
- **Clean Architecture & DDD Invariants**: Pure domain entities with strongly-typed identifiers, value objects, immutable domain events, and functional error handling (`Result<T>`) without control-flow exceptions.
- **High-Throughput Persistence**: Dapper micro-ORM with raw, index-optimized SQL and PostgreSQL `UNNEST` array batching instead of heavy, unpredictable ORMs.

---

## 2. Architectural Layers & 7-Tier Taxonomy

The ecosystem categorizes its **27 public MIT OSS libraries** (**343 published NuGet packages**, **343 Category A packable packages**, plus **2 unpublished local-only Category B libraries** totaling **345 packable packages**) into a strict unidirectional dependency hierarchy:

```mermaid
graph TD
    subgraph L6["Tier 6: Reference Applications & UI"]
        API["dotnet-enterprise-api (Clean Architecture Host)"]
        SPA["angular-enterprise-app (Angular 22 / Signals)"]
    end

    subgraph L4["Tier 4: Enterprise Reliability & Cross-Cutting"]
        OUT["dotnet-outbox (Transactional Outbox)"]
        IDEM["dotnet-idempotency (Idempotency Engine)"]
        CONC["dotnet-concurrency (OCC & CAS Concurrency)"]
        LOCK["dotnet-distributedlock (Distributed Locks)"]
        TENANT["dotnet-multitenancy (Tenant Isolation)"]
        SEC["dotnet-security (AES-GCM / Shamir / Crypto)"]
        AUDIT["dotnet-auditing (Audit Trails & Evidence)"]
        RESIL["dotnet-resilience (Polly Pipelines / Fallbacks)"]
        MSG["dotnet-messaging (Outbox / Event Dispatching)"]
        PROC["dotnet-processes (Saga / Process Manager)"]
        CACHE["dotnet-caching (L1 Memory + L2 Redis)"]
        RATE["dotnet-ratelimiting (Token Bucket / Sliding Window)"]
        HOOK["dotnet-webhooks (Resilient Outbound Dispatch)"]
    end

    subgraph L3["Tier 3: Persistence & Data Access"]
        DAP["dotnet-dapper-extensions (Unit of Work / Query)"]
        SQLB["dotnet-sql-builder (Type-Safe Query Composition)"]
        TX["dotnet-transaction (Ambient & Scoped Transactions)"]
        PAG["dotnet-pagination (Keyset & Cursor Pagination)"]
        PG["postgresql-lab (EXPLAIN ANALYZE Benchmarks)"]
    end

    subgraph L2["Tier 2: Application Orchestration"]
        MED["dotnet-mediator (Zero-Allocation CQRS Engine)"]
        MAP["dotnet-mapper (Source Generated Object Mapping)"]
        EVT["dotnet-events (Application Event Contracts)"]
    end

    subgraph L1["Tier 1: Domain Primitives & Modeling"]
        SK["dotnet-shared-kernel (Entity, AggregateRoot, DomainEvent)"]
        DP["dotnet-domain-primitives (Strongly-Typed IDs & Types)"]
        VO["dotnet-value-objects (Money, Fiscal, Address VOs)"]
        SPEC["dotnet-specification (Executable Business Rules)"]
    end

    subgraph L0["Tier 0: Foundational Primitives"]
        RES["dotnet-result (Value-type Result Pattern & Telemetry)"]
        TEST["testing-patterns-dotnet (Unit · Integration · Stryker)"]
    end

    L6 --> L4
    L6 --> L3
    L6 --> L2
    L4 --> L3
    L4 --> L2
    L3 --> L2
    L2 --> L1
    L1 --> L0
```

### Tier Definitions

| Tier | Role | Responsibilities | Key Packages |
| :---: | :--- | :--- | :--- |
| **Tier 0** | **Foundations** | Zero-dependency root primitives, functional railway error handling, error descriptors, and test harnesses. | `EricksonLopez.Result`, `EricksonLopez.Result.FluentValidation` |
| **Tier 1** | **Domain Modeling** | Pure business entities, aggregate roots, strongly-typed IDs, immutable value objects, domain specifications. | `EricksonLopez.SharedKernel`, `EricksonLopez.DomainPrimitives`, `EricksonLopez.ValueObjects` |
| **Tier 2** | **Application CQRS** | In-process command/query dispatching, source-generated object mappers, pipeline behaviors, validation hooks. | `EricksonLopez.Mediator`, `EricksonLopez.Mapper`, `EricksonLopez.Events` |
| **Tier 3** | **Persistence & Data** | Micro-ORM abstractions, raw SQL builders, keyset pagination, Unit of Work, and high-throughput PostgreSQL batching. | `EricksonLopez.DapperExtensions`, `EricksonLopez.SqlBuilder`, `EricksonLopez.Transaction` |
| **Tier 4** | **Enterprise Reliability** | Distributed consistency: Outbox pattern, idempotency keys, optimistic concurrency control, multi-tenancy, cryptography. | `EricksonLopez.Outbox`, `EricksonLopez.Idempotency`, `EricksonLopez.Concurrency`, `EricksonLopez.Security` |
| **Tier 5** | **Hardware & I/O** | Specialized device protocols, POS printer commands (ESC/POS), XML schema validators with Anti-XXE defaults. | `EricksonLopez.Printing`, `EricksonLopez.Xml.Validation` |
| **Tier 6** | **Reference Solutions** | Executable proof-of-architecture hosts, modular Clean Architecture APIs, and reactive Single Page Applications. | `dotnet-enterprise-api`, `angular-enterprise-app` |

---

## 3. How Packages Compose (Execution Pipeline)

In a typical production request processed by `dotnet-enterprise-api`, the components compose deterministically:

```text
HTTP Request
  │
  ▼
[ASP.NET Core Minimal API Endpoint]
  │
  ├─► EricksonLopez.RateLimiting (IP / Client token bucket check)
  ├─► EricksonLopez.Security (JWT validation & claims extraction)
  ├─► EricksonLopez.MultiTenancy (Tenant resolution from header/host)
  │
  ▼
[Application Boundary: EricksonLopez.Mediator]
  │
  ├─► Pipeline Behavior 1: EricksonLopez.Diagnostics (Activity & Tracing)
  ├─► Pipeline Behavior 2: EricksonLopez.Validation / Mediator.FluentValidation (Command validation, ADR-048)
  ├─► Pipeline Behavior 3: EricksonLopez.Idempotency (Idempotency-Key deduplication)
  ├─► Pipeline Behavior 4: EricksonLopez.Resilience (Timeout & Retry execution)
  │
  ▼
[Command Handler Execution]
  │
  ├─► EricksonLopez.SharedKernel / DomainPrimitives (Load Aggregate Root)
  ├─► Domain Logic Execution (Mutate state, raise DomainEvent)
  │
  ▼
[Infrastructure Boundary: EricksonLopez.Dapper & Transaction]
  │
  ├─► EricksonLopez.Transaction (Open explicit NpgsqlTransaction)
  ├─► EricksonLopez.DapperExtensions.PostgreSql (Persist mutated aggregate state)
  ├─► EricksonLopez.Outbox (Persist DomainEvent to outbox table in SAME transaction)
  ├─► Commit Transaction
  │
  ▼
[EricksonLopez.Result<T> Returned to Endpoint]
  │
  ▼
HTTP 200 OK / 201 Created (or 400/409 with RFC 7807 ProblemDetails from Result.Error)
```

---

## 4. Grounded Benchmarks & Physical Performance

All performance claims within the ecosystem originate from reproducible benchmarks executed in [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) or BenchmarkDotNet harness suites:

- **PostgreSQL `UNNEST` Bulk Inserts**:
  - *Result*: **125,000 rows/second** sustained ingestion throughput.
  - *Methodology*: Measured via PostgreSQL 17 `EXPLAIN (ANALYZE, BUFFERS)` comparing multi-value raw `UNNEST(@Ids, @Values)` vs sequential row-by-row inserts.
- **Keyset Pagination vs OFFSET**:
  - *Result*: **0.31 ms execution time** at offset depth equivalent to Page 25,000 (2.2M row table).
  - *Methodology*: Tested in `postgresql-lab` Lab 04 using B-Tree indexed composite keys `(created_at, id)` vs standard `LIMIT 50 OFFSET 1250000` (which degrades to > 450 ms).
- **Struct `Result<T>` Allocation Profile**:
  - *Result*: **0 bytes heap allocation** on synchronous success paths when returning `Result<TValue>` containing value types or cached reference singletons.

---

## 5. Where to Start

Depending on your engineering focus, explore the ecosystem via these entry points:

1. **Normative Standards**: Read the [Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook) for our architectural decisions (ADRs), naming conventions, and testing contracts.
2. **Foundations**: Review [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) for our zero-allocation railway-oriented error handling paradigm.
3. **CQRS & Mediation**: Review [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) for our Native AOT-friendly in-process dispatcher.
4. **Reliability & Consistency**: Study [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) and [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency) for distributed system safety.
5. **Reference Implementation**: Inspect [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) to see all packages composed in a production-ready Clean Architecture API.
6. **Package Catalog**: Browse the complete index of all 345 packable packages (343 published) in [Package Catalog](package-catalog.md).
7. **Technology Matrix**: Review supported platforms and dependencies in [Technology Matrix](technology-matrix.md).

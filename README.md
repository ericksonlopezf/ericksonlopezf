<!-- Section: Header -->
<div align="center">

# Erickson Lopez
### .NET Architecture & Engineering Ecosystem

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=220&section=header&text=EricksonLopez%20Ecosystem&fontSize=42&fontColor=ffffff&fontAlignY=35&desc=Architecture%20·%20Invariants%20·%20Native%20AOT%20·%20PostgreSQL&descSize=16&descAlignY=55&animation=fadeIn" width="100%" alt="EricksonLopez Ecosystem Header Graphic" />

![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&pause=1000&color=58A6FF&center=true&vCenter=true&random=false&width=780&lines=Every+invariant+is+enforced+at+compile-time.;Every+architectural+decision+is+codified+in+the+Handbook.;Every+performance+claim+is+backed+by+benchmarks.;.NET+10+%2B+Native+AOT+%2B+Dapper+%2B+PostgreSQL+17)

<br/>

[![.NET 10](https://img.shields.io/badge/.NET_10-512BD4?style=flat-square&logo=dotnet&logoColor=white)](https://dotnet.microsoft.com/)
[![C# 14](https://img.shields.io/badge/C%23_14-239120?style=flat-square&logo=csharp&logoColor=white)](https://learn.microsoft.com/dotnet/csharp/)
[![Native AOT](https://img.shields.io/badge/Native_AOT-Enforced-success?style=flat-square&logo=speedtest&logoColor=white)](https://learn.microsoft.com/dotnet/core/deploying/native-aot/)
[![PostgreSQL 17](https://img.shields.io/badge/PostgreSQL_17-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![NuGet Packages](https://img.shields.io/badge/NuGet_Packages-343_Published-blue?style=flat-square&logo=nuget&logoColor=white)](https://www.nuget.org/profiles/ericksonlopezf)
[![Total Downloads](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/ericksonlopezf/ericksonlopezf/main/.github/nuget-stats.json&style=flat-square&logo=nuget)](https://www.nuget.org/profiles/ericksonlopezf)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Erickson_Lopez-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/ericksonlopezf)
[![Sponsor](https://img.shields.io/badge/Sponsor-EricksonLopez-ff69b4?style=flat-square&logo=githubsponsors&logoColor=white)](#17-sponsoring--financial-support)

</div>

<br/>

## 📑 Table of Contents

- [1. Ecosystem Overview](#1-ecosystem-overview)
- [2. What is EricksonLopez? (WHAT · WHY · HOW · WHERE)](#2-what-is-ericksonlopez-what--why--how--where)
- [3. Ecosystem Architecture & Boundary Invariants](#3-ecosystem-architecture--boundary-invariants)
- [4. The 7 Package Tiers](#4-the-7-package-tiers)
- [5. Core Libraries & Capabilities](#5-core-libraries--capabilities)
- [6. Enterprise Capabilities Matrix](#6-enterprise-capabilities-matrix)
- [7. Reference Architecture & Production API](#7-reference-architecture--production-api)
- [8. DevSecOps & Quality Assurance Pipeline](#8-devsecops--quality-assurance-pipeline)
- [9. Engineering Handbook as Normative Center](#9-engineering-handbook-as-normative-center)
- [10. Pedagogical Learning Path (Level 0 → Level 6)](#10-pedagogical-learning-path-level-0--level-6)
- [11. Empirical Benchmarks & Performance Grounding](#11-empirical-benchmarks--performance-grounding)
- [12. Testing & Verification Standards](#12-testing--verification-standards)
- [13. Native AOT & Zero-Reflection Mandate](#13-native-aot--zero-reflection-mandate)
- [14. Open Source Credibility & Governance](#14-open-source-credibility--governance)
- [15. Canonical Pinned Repositories](#15-canonical-pinned-repositories)
- [16. Curated Repository Matrix](#16-curated-repository-matrix)
- [17. Sponsoring & Financial Support](#17-sponsoring--financial-support)
- [18. Verified Architecture Milestones](#18-verified-architecture-milestones)
- [19. Contributing & Licensing](#19-contributing--licensing)

---

<a id="1-ecosystem-overview"></a>
## 1. Ecosystem Overview

> [!NOTE]
> **This is the public portal of the EricksonLopez .NET engineering ecosystem.**
> 
> Rather than a generic developer resume, this profile serves as the architectural index for **27 public MIT open-source libraries** (**343 published NuGet packages**, **343 Category A packable packages**, plus **2 unpublished local-only libraries** totaling **345 packable packages**), reference implementations, and an exhaustive **Engineering Handbook**. Every library exists to solve concrete distributed systems, persistence, and domain modeling challenges under strict compile-time invariants.

```text
    ┌────────────────────────────────────────────────────────┐
    │              Engineering Handbook                      │
    │              (WHY / RULES / STANDARDS)                 │
    └──────────────────────────┬─────────────────────────────┘
                               │ codifies
                               ▼
    ┌────────────────────────────────────────────────────────┐
    │          343 Published NuGet Packages                  │
    │          (343 Cat A / 345 Total Packable)              │
    └──────────────────────────┬─────────────────────────────┘
                               │ composes into
                               ▼
    ┌────────────────────────────────────────────────────────┐
    │             dotnet-enterprise-api                      │
    │         (HOW / EXECUTABLE IMPLEMENTATION)              │
    └────────────────────┬─────────────────┬─────────────────┘
                         │ validated by    │ measured by
                         ▼                 ▼
             ┌──────────────────┐   ┌──────────────────┐
             │ Automated Tests  │   │  postgresql-lab  │
             │ (100% Green CI)  │   │ (EXPLAIN ANALYZE)│
             └──────────────────┘   └──────────────────┘
```

---

<a id="2-what-is-ericksonlopez-what--why--how--where"></a>
## 2. What is EricksonLopez? (WHAT · WHY · HOW · WHERE)

| Dimension | Architectural Mandate |
| :--- | :--- |
| **WHAT** | A modular, production-ready .NET 10 / C# 14 engineering ecosystem featuring **27 public MIT OSS libraries** (**343 published NuGet packages**, **343 Category A packable packages**, plus **2 local-only unpublished libraries** totaling **345 packable packages**) engineered for Domain-Driven Design (DDD), Clean Architecture, high-throughput relational persistence, distributed reliability, and Native AOT compilation. |
| **WHY** | Modern enterprise software often drowns in unconstrained reflection, leaky ORMs, runtime configuration surprises, hidden dependencies, and undocumented architectural drift. EricksonLopez enforces **correctness over convenience** and **compile-time guarantees over runtime magic**. |
| **HOW** | Pure domain models encapsulated via strongly-typed IDs; functional error propagation (`Result<T>`) eliminating business exceptions; zero-allocation mediator pipelines; raw PostgreSQL `UNNEST` array batching via Dapper; and resilient Transactional Outbox, Idempotency, and Concurrency engines. |
| **WHERE** | Published on [NuGet.org](https://www.nuget.org/profiles/ericksonlopezf) under the `EricksonLopez.*` root namespace; open-sourced on [GitHub](https://github.com/ericksonlopezf); codified in the [Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook); and demonstrated in [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) and [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app). |

---

<a id="3-ecosystem-architecture--boundary-invariants"></a>
## 3. Ecosystem Architecture & Boundary Invariants

The architecture enforces a strict unidirectional dependency hierarchy. Inner domain layers are completely decoupled from external frameworks, protocols, and persistence mechanisms.

```mermaid
graph TD
    subgraph L6["Tier 6: Reference Applications & UI"]
        API["dotnet-enterprise-api (Clean Architecture Host)"]
        SPA["angular-enterprise-app (Angular 22 / Signals)"]
    end

    subgraph L4["Tier 4: Enterprise Reliability & Cross-Cutting"]
        OUT["dotnet-outbox (Transactional Outbox)"]
        IDEM["dotnet-idempotency (Idempotency Engine)"]
        CONC["dotnet-concurrency (OCC & CAS Engine)"]
        LOCK["dotnet-distributedlock (Distributed Locks)"]
        TENANT["dotnet-multitenancy (Tenant Isolation)"]
        SEC["dotnet-security (AES-GCM / Shamir Secret Sharing)"]
        AUDIT["dotnet-auditing (Cryptographic Audit Trails)"]
        RESIL["dotnet-resilience (Polly Pipelines & Circuit Breakers)"]
        MSG["dotnet-messaging (Broker Abstractions & Dispatchers)"]
        PROC["dotnet-processes (Saga Orchestration & Process Managers)"]
        CACHE["dotnet-caching (L1 Memory + L2 Redis Engine)"]
        RATE["dotnet-ratelimiting (Token Bucket & Sliding Window)"]
        HOOK["dotnet-webhooks (Resilient Outbound Dispatch)"]
    end

    subgraph L3["Tier 3: Persistence & Data Access"]
        DAP["dotnet-dapper-extensions (Unit of Work & Dapper Extensions)"]
        SQLB["dotnet-sql-builder (Type-Safe Query Composition)"]
        TX["dotnet-transaction (Explicit Npgsql Transactions)"]
        PAG["dotnet-pagination (Keyset & Cursor Pagination)"]
        PG["postgresql-lab (EXPLAIN ANALYZE Benchmarks)"]
    end

    subgraph L2["Tier 2: Application Orchestration"]
        MAP["dotnet-mapper (Source-Generated Object Mapping)"]
        MED["dotnet-mediator (Zero-Allocation CQRS Dispatcher)"]
        EVT["dotnet-events (Application Event Contracts)"]
    end

    subgraph L1["Tier 1: Domain Primitives & Modeling"]
        SK["dotnet-shared-kernel (BaseEntity, AggregateRoot, DomainEvent)"]
        DP["dotnet-domain-primitives (Strongly-Typed IDs & Primitives)"]
        VO["dotnet-value-objects (Money, Fiscal, Address VOs)"]
        SPEC["dotnet-specification (Pure Business Specifications)"]
    end

    subgraph L0["Tier 0: Foundational Primitives"]
        RES["dotnet-result (Struct Result&lt;T&gt; Pattern & Error Descriptors)"]
        TEST["testing-patterns-dotnet (Unit · Integration · Mutation Testing)"]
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

### Architectural Boundaries & Prohibited Anti-Patterns

To guarantee compile-time correctness and prevent architectural drift, the ecosystem enforces hard boundaries codified in [PACKAGE-RELATIONSHIP-MAP.md](PACKAGE-RELATIONSHIP-MAP.md):

| Combination | Architectural Status | Normative Decision & Rationale |
| :--- | :---: | :--- |
| **`EricksonLopez.Mediator` + `MediatR`** | `FORBIDDEN` | Eliminates duplicate dispatch pipelines and runtime reflection. Core code uses compile-time struct dispatch exclusively ([HB-ADR-006](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-006-ecosystem-anti-overlap-and-forbidden-abstractions.md)). |
| **`EricksonLopez.DapperExtensions` + `EF Core`** | `FORBIDDEN` | Eliminates dual-ORM confusion, leaky abstractions, and connection pool fragmentation ([HB-ADR-002](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-002-dapper-over-efcore.md)). |
| **`EricksonLopez.Mapper` + `AutoMapper`** | `FORBIDDEN` | AutoMapper relies on dynamic runtime reflection which breaks Native AOT trimming invariants. |

> 🧩 *Integration adapters (such as `EricksonLopez.Result.AspNetCore`, `EricksonLopez.Result.FluentValidation`, `EricksonLopez.MultiTenancy.Dapper`) exist strictly to connect boundaries without violating layer isolation.*

---

<a id="4-the-7-package-tiers"></a>
## 4. The 7 Package Tiers

Every package across the ecosystem is categorized within one of 7 architectural tiers:

| Tier | Role | Responsibilities | Key Packages | Layer |
| :---: | :--- | :--- | :--- | :---: |
| **L0** | **Foundations** | Zero-dependency root primitives, functional railway error handling (`Result<T>`), telemetry anchors, and test harnesses. | `EricksonLopez.Result`, `EricksonLopez.Result.FluentValidation` | Foundation |
| **L1** | **Domain Modeling** | Pure business models, aggregate roots, strongly-typed IDs, immutable value objects, and composable business specifications. | `EricksonLopez.SharedKernel`, `EricksonLopez.DomainPrimitives`, `EricksonLopez.ValueObjects`, `EricksonLopez.Specification` | Domain |
| **L2** | **Application CQRS** | In-process command and query dispatching, compile-time Roslyn source-generated mappers, and domain event contracts. | `EricksonLopez.Mediator`, `EricksonLopez.Mapper`, `EricksonLopez.Events` | Application |
| **L3** | **Persistence & Data** | Dapper micro-ORM extensions, index-aware SQL builders, transactional Unit of Work, and keyset pagination. | `EricksonLopez.DapperExtensions`, `EricksonLopez.SqlBuilder`, `EricksonLopez.Transaction`, `EricksonLopez.Pagination` | Infrastructure |
| **L4** | **Enterprise Reliability** | Distributed systems guarantees: Transactional Outbox, idempotency keys, OCC/CAS concurrency, multi-tenancy, and cryptography. | `EricksonLopez.Outbox`, `EricksonLopez.Idempotency`, `EricksonLopez.Concurrency`, `EricksonLopez.Security`, `EricksonLopez.MultiTenancy` | Cross-Cutting |
| **L5** | **Hardware & Peripherals** | Specialized ESC/POS thermal printing protocols, binary rasterizers, and hardened Anti-XXE XML validators. | `EricksonLopez.Printing`, `EricksonLopez.Xml.Validation` | Infrastructure |
| **L6** | **Reference Solutions** | Executable proof-of-architecture implementations: modular Clean Architecture APIs and reactive frontend applications. | `dotnet-enterprise-api`, `angular-enterprise-app` | Presentation |

> 📖 *For the complete index of all 343 published NuGet packages and 343 Category A packable packages (345 total including 2 local-only unpublished packages) categorized by tier, see [docs/ecosystem/package-catalog.md](docs/ecosystem/package-catalog.md).*

---

<a id="5-core-libraries--capabilities"></a>
## 5. Core Libraries & Capabilities

### L0 · Foundational Primitives
- [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) (20 packages published & packable): Struct-based, zero-allocation Result pattern for functional railway error handling. Features rich error classification (`NotFound`, `Validation`, `Conflict`, `Forbidden`), OpenTelemetry Activity enrichment, and ASP.NET Core RFC 7807 `ProblemDetails` transformation.
- [`dotnet-domain-primitives`](https://github.com/ericksonlopezf/dotnet-domain-primitives) (14 packages published & packable): Compile-time strongly-typed identifiers and domain primitives with zero runtime overhead.
- [`dotnet-events`](https://github.com/ericksonlopezf/dotnet-events) (7 packages published & packable): Decoupled application event contracts, CloudEvents v1.0 integration, and serialization primitives.

### L1 · Domain-Driven Design Primitives
- [`dotnet-shared-kernel`](https://github.com/ericksonlopezf/dotnet-shared-kernel) (7 published · 8 packable): Pure DDD contracts including `Entity<TId>`, `AggregateRoot<TId>`, and `DomainEvent`.
- [`dotnet-value-objects`](https://github.com/ericksonlopezf/dotnet-value-objects) (13 published · 14 packable): Immutable value objects (`Money`, `TaxId`, `Address`, `Email`) with encapsulated domain invariants.
- [`dotnet-specification`](https://github.com/ericksonlopezf/dotnet-specification) (17 packages published & packable): Composable business rule specifications supporting boolean algebraic composition (`And`, `Or`, `Not`) and Dapper/SQL adapters.

### L2 · Application Mediation, Caching & Persistence Foundations
- [`dotnet-mapper`](https://github.com/ericksonlopezf/dotnet-mapper) (7 packages published & packable): Compile-time, reflection-free Roslyn source-generated object-to-object mapper compatible with Native AOT trimming.
- [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) (8 published · 10 packable): High-throughput, zero-allocation CQRS mediator built natively for .NET 10. Powered by Roslyn Source Generators (`EricksonLopez.Mediator.Generator`) for compile-time handler discovery with 0 reflection. Includes `EricksonLopez.Validation` (`ADR-048`) and decoupled pipeline behaviors for FluentValidation, caching, telemetry, rate limiting, and `Result` propagation (with resilience handled by `EricksonLopez.Resilience.Mediator` per `ADR-036`).
- [`dotnet-dapper-extensions`](https://github.com/ericksonlopezf/dotnet-dapper-extensions) (11 published · 12 packable): Advanced micro-ORM extensions providing explicit Unit of Work patterns, source-generated data readers, and high-performance PostgreSQL `UNNEST` array batching across PostgreSQL, SQL Server, MySQL, MariaDB, Oracle, and SQLite.
- [`dotnet-sql-builder`](https://github.com/ericksonlopezf/dotnet-sql-builder) (16 packages published & packable): Immutable, Native AOT-ready SQL query builder for parameterized dynamic queries without string concatenation vulnerabilities.
- [`dotnet-transaction`](https://github.com/ericksonlopezf/dotnet-transaction) (11 published · 15 packable): Explicit, composable transactional pipeline decorators and scoped database transaction scopes.
- [`dotnet-pagination`](https://github.com/ericksonlopezf/dotnet-pagination) (17 packages published & packable): Keyset and cursor-based pagination engine (`EricksonLopez.Pagination.Dapper`, `ADR-056`) designed to eliminate high-offset database scan degradation.

### L4 · Enterprise Reliability & Distributed Invariants
- [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) (33 published · 44 packable across `EricksonLopez.Outbox.*` & `EricksonLopez.Inbox.*`): Production-grade Transactional Outbox and separated Inbox pattern engine guaranteeing at-least-once delivery, CloudEvents v1.0 mapping (`ADR-063`), PostgreSQL advisory lock sweeping, and atomic database state transitions.
- [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency) (13 packages published & packable): Architectural idempotency key engine enforcing effectively-once semantics across distributed network retries.
- [`dotnet-concurrency`](https://github.com/ericksonlopezf/dotnet-concurrency) (13 packages published & packable): Optimistic Concurrency Control (OCC) and Compare-And-Swap (CAS) state validation mechanisms preventing race conditions.
- [`dotnet-distributedlock`](https://github.com/ericksonlopezf/dotnet-distributedlock) (8 packages published & packable): Distributed locking and mutual exclusion engine backed by Redis and PostgreSQL advisory locks (`ADR-049`).
- [`dotnet-multitenancy`](https://github.com/ericksonlopezf/dotnet-multitenancy) (15 published · 16 packable): Multi-tenancy isolation engine supporting discriminator columns, tenant schemas, ambient execution context (`ADR-059`), and PostgreSQL Row-Level Security (RLS).
- [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) (21 published · 23 packable): Enterprise cryptographic foundation: AES-256-GCM envelope encryption, Shamir's Secret Sharing (SSS), BCrypt, real Azure Key Vault & HashiCorp Vault SDKs (`ADR-045`), PKI/OCSP/CRL/TSA (`ADR-047`), ZeroTrust ABAC + PostgreSQL revocation (`ADR-052`), and Native AOT XmlDSig C14N (`ADR-054`).
- [`dotnet-resilience`](https://github.com/ericksonlopezf/dotnet-resilience) (7 packages published & packable): Composable Polly v8 fault-tolerance pipelines (Circuit Breaker, Hedging, Fallback, Exponential Backoff, and Mediator integration).
- [`dotnet-auditing`](https://github.com/ericksonlopezf/dotnet-auditing) (12 published · 16 packable): Tamper-evident, cryptographically verifiable audit trails with PostgreSQL `UNNEST` batching (`ADR-051`).
- [`dotnet-messaging`](https://github.com/ericksonlopezf/dotnet-messaging) (11 published · 12 packable): Distributed message contracts, broker dispatchers, and CloudEvents/Outbox bridges (`ADR-057`).
- [`dotnet-processes`](https://github.com/ericksonlopezf/dotnet-processes) (16 packages published & packable): Zero-reflection Process Managers and distributed Saga orchestration with PostgreSQL relational projections (`ADR-046`).
- [`dotnet-caching`](https://github.com/ericksonlopezf/dotnet-caching) (2 packages published & packable): Enterprise multi-tier caching (`Microsoft.Extensions.Caching.Hybrid` L1 + Redis L2, tenant prefix isolation per `ADR-050`).
- [`dotnet-ratelimiting`](https://github.com/ericksonlopezf/dotnet-ratelimiting) (3 packages published & packable): High-throughput Token Bucket & Sliding Window rate limiting middleware.
- [`dotnet-webhooks`](https://github.com/ericksonlopezf/dotnet-webhooks) (3 published · 4 packable): Resilient outbound/inbound webhook engine with constant-time HMAC verification, replay protection, SSRF DNS defense, and DLQ (`ADR-053`).

### L5 · Hardware & Peripherals
- [`dotnet-printing`](https://github.com/ericksonlopezf/dotnet-printing) (8 packages published & packable): ESC/POS thermal printing protocols, ZPL labels, and hardware communication abstractions.
- [`dotnet-xml`](https://github.com/ericksonlopezf/dotnet-xml) (1 package published & packable): High-performance XSD validation engine with hardened Anti-XXE defaults (`DtdProcessing.Prohibit`, `XmlResolver = null`).

> *Note: Two early-stage local-only libraries (`dotnet-observability` and `dotnet-ecosystem`, 1 package each) remain unpublished (`isPublished: false`) and are excluded from NuGet.org publication totals.*

---

<a id="6-enterprise-capabilities-matrix"></a>
## 6. Enterprise Capabilities Matrix

| Architectural Capability | Concrete Invariant Solved | Primary Package(s) | Benchmark / Test Evidence |
| :--- | :--- | :--- | :--- |
| **Functional Error Flow** | Eliminates exceptions for domain logic failures; unifies HTTP status mapping. | `EricksonLopez.Result` | Zero-allocation struct path; [HB-ADR-001](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-001-result-over-exceptions.md) |
| **CQRS In-Process Mediation** | Decouples command execution from query evaluation with Native AOT pipeline behaviors. | `EricksonLopez.Mediator` | 100% green test suite; 0-allocation struct pipeline dispatch |
| **High-Throughput Batching** | Eliminates single-row insert round-trips via PostgreSQL array binding. | `EricksonLopez.DapperExtensions` | **Up to 125,000 rows/sec** bulk throughput in `postgresql-lab` (15x speedup) |
| **Deterministic Pagination** | Eliminates `OFFSET` scan degradation on deep tabular datasets. | `EricksonLopez.Pagination` | **0.31 ms** constant execution time at depth 500,000 (`postgresql-lab/05-pagination`) |
| **At-Least-Once Delivery** | Prevents distributed dual-write inconsistencies between database and message broker. | `EricksonLopez.Outbox` | Tested via Testcontainers PostgreSQL transaction isolation & advisory locks |
| **Exactly-Once Semantics** | Prevents duplicate command execution under HTTP retries and network partitions. | `EricksonLopez.Idempotency` | Validated under concurrent HTTP retry race condition suites |
| **Optimistic Concurrency** | Prevents lost update anomalies on concurrent aggregate mutations. | `EricksonLopez.Concurrency` | CAS validation under high-contention concurrent threads |
| **Tenant Isolation** | Enforces data separation across multi-tenant environments with zero cross-tenant leakage. | `EricksonLopez.MultiTenancy` | Integration test suite verifying PostgreSQL native RLS policy enforcement |
| **Cryptographic Secrecy** | Protects sensitive credentials and keys via threshold secret sharing and authenticated ciphers. | `EricksonLopez.Security` | AES-256-GCM and Shamir's Secret Sharing threshold validation tests |

---

<a id="7-reference-architecture--production-api"></a>
## 7. Reference Architecture & Production API

The ecosystem provides open-source reference implementations demonstrating how its packages compose into executable architectures:

### 🏗️ [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api)
- **Role**: Clean Architecture reference API host demonstrating the end-to-end composition of all platform tiers.
- **Stack**: .NET 10 Minimal APIs, C# 14, Dapper, Npgsql, PostgreSQL 17, FluentValidation, OpenTelemetry.
- **Architectural Highlights**:
  - Full request-to-database pipeline: Rate Limiting → JWT Security → Multi-Tenancy → Mediator Pipeline → Domain Aggregate → Unit of Work → Transactional Outbox.
  - **100% Native AOT compilation verified** (`PublishAot=true`).
  - Zero raw exception throwing for business flows; all responses returned via RFC 7807 `ProblemDetails`.

### 🖥️ [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app)
- **Role**: Modern Single Page Application reference consuming the Enterprise API.
- **Stack**: Angular 22, TypeScript 5.8, Tailwind CSS 4, standalone components, fine-grained Signals.
- **Architectural Highlights**:
  - State management powered by native Angular Signals (zero NgRx runtime overhead; [HB-ADR-003](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-003-signals-over-ngrx.md)).
  - Contract-synchronized DTOs matching backend Result pattern structures.

---

<a id="8-devsecops--quality-assurance-pipeline"></a>
## 8. DevSecOps & Quality Assurance Pipeline

The ecosystem enforces an automated, multi-stage DevSecOps pipeline where the build pipeline immediately halts on any quality or security breach:

```text
                  Developer
                       │
                     Push
                       │
                  GitHub Repo
                       │
                 GitHub Actions
                       │
                       ▼
                 Checkout Code
                       │
                       ▼
                    Restore
                       │
                       ▼
                     Build (WarningsAsErrors = true)
                       │
                       ▼
                 Unit Testing (xUnit)
                       │
                       ▼
                 Coverlet (Code Coverage >= 85%)
                       │
                       ▼
                 CodeQL (SAST Security Analysis)
                       │
                       ▼
                 Gitleaks (Secret Leak Detection)
                       │
                       ▼
                 Trivy (Dependencies & Vulnerabilities)
                       │
                       ▼
                 SonarQube (Smells + Bugs + Maintainability)
                       │
                       ▼
                 Quality Gate
                       │
                  PASS / FAIL
                  /                        FAIL         PASS
                │             │
          Pipeline dies   Docker Multi-Stage Build
                          & Artifact Verification
```

---

<a id="9-engineering-handbook-as-normative-center"></a>
## 9. Engineering Handbook as Normative Center

The entire ecosystem is governed by the **[Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook)**. 

> *Hierarchy of Truth:*  
> **Code > Tests > Public APIs > Package Metadata > Empirical Benchmarks > Engineering Handbook > Documentation**

### Direct Handbook References
- **Foundations & Principles**: [Design Principles](https://github.com/ericksonlopezf/engineering-handbook/blob/main/principles/ERICKSONLOPEZ-ENGINEERING-PRINCIPLES.md) · [Clean Architecture](https://github.com/ericksonlopezf/engineering-handbook/blob/main/principles/clean-architecture.md)
- **Domain Modeling**: [Domain-Driven Design Handbook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/ddd/DDD-HANDBOOK.md) · [Domain Rulebook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/domain/DOMAIN-RULEBOOK.md)
- **Persistence & Data**: [Infrastructure & Dapper Rulebook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/infrastructure/INFRASTRUCTURE-RULEBOOK.md) · [Database Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/database/DATABASE-ENGINEERING-HANDBOOK.md)
- **Distributed Reliability**: [Outbox & Inbox Rulebook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/outbox/OUTBOX-INBOX-RULEBOOK.md) · [Idempotency Rulebook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/idempotency/IDEMPOTENCY-RULEBOOK.md) · [Async & Concurrency Rulebook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/concurrency/ASYNC-CONCURRENCY-RULEBOOK.md)
- **Security & Cryptography**: [Security Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/security/SECURITY-ENGINEERING-HANDBOOK.md) · [Multi-Tenancy RLS](https://github.com/ericksonlopezf/engineering-handbook/blob/main/multitenancy/MULTI-TENANCY-RULEBOOK.md)
- **Performance & Trimming**: [Native AOT Guidelines](https://github.com/ericksonlopezf/engineering-handbook/blob/main/aot/AOT-GUIDELINES.md) · [Performance Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook/blob/main/performance/PERFORMANCE-ENGINEERING-HANDBOOK.md)
- **Handbook Pedagogical ADRs (`ADR-043`)**:
  - [HB-ADR-001: Result Pattern Over Business Exceptions](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-001-result-over-exceptions.md)
  - [HB-ADR-002: Dapper & Raw SQL Over Object-Relational Mappers](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-002-dapper-over-efcore.md)
  - [HB-ADR-003: Fine-Grained Signals Over Heavy State Frameworks](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-003-signals-over-ngrx.md)
  - [HB-ADR-004: Keyset Pagination Over OFFSET/FETCH Scans](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-004-keyset-pagination.md)
  - [HB-ADR-005: Pre-Handler Validation Pipeline Over Domain-Only Validation](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-005-fluent-validation-pipeline.md)
  - [HB-ADR-006: Ecosystem Anti-Overlap and Capability Ownership](https://github.com/ericksonlopezf/engineering-handbook/blob/main/adrs/HB-ADR-006-ecosystem-anti-overlap-and-forbidden-abstractions.md)

---

<a id="10-pedagogical-learning-path-level-0--level-6"></a>
## 10. Pedagogical Learning Path (Level 0 → Level 6)

Follow this progression to master the concepts and implementation patterns of the ecosystem:

```text
Level 0: Foundation Primitives ──► Result<T>, Error Descriptors, Railway Flow
   │
   ▼
Level 1: Domain-Driven Design ──► Entities, Aggregate Roots, Strongly-Typed IDs, Value Objects
   │
   ▼
Level 2: Application CQRS    ──► Mediator Pipelines, Source Generators, DTO Mappers
   │
   ▼
Level 3: Data & Persistence  ──► Dapper Micro-ORM, Raw SQL, Keyset Pagination, UNNEST Batching
   │
   ▼
Level 4: Reliability Engines ──► Transactional Outbox, Idempotency Keys, OCC Concurrency
   │
   ▼
Level 5: Enterprise Systems  ──► Multi-Tenancy Isolation, AES-GCM / Shamir Crypto, Auditing
   │
   ▼
Level 6: Production Mastery  ──► Native AOT Trimming, Reference APIs, Single Page Applications
```

1. **Level 0 — Foundation**: Adopt [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) to eradicate runtime exceptions for control flow.
2. **Level 1 — Domain Modeling**: Structure core logic with [`dotnet-shared-kernel`](https://github.com/ericksonlopezf/dotnet-shared-kernel) and [`dotnet-domain-primitives`](https://github.com/ericksonlopezf/dotnet-domain-primitives).
3. **Level 2 — Application Orchestration**: Implement decoupled command handling with [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator).
4. **Level 3 — Relational Persistence**: Replace opaque ORM queries with high-throughput [`dotnet-dapper-extensions`](https://github.com/ericksonlopezf/dotnet-dapper-extensions) and [`dotnet-pagination`](https://github.com/ericksonlopezf/dotnet-pagination).
5. **Level 4 — Distributed Invariants**: Ensure consistency using [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) and [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency).
6. **Level 5 — Enterprise Hardening**: Enforce security with [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) and isolation via [`dotnet-multitenancy`](https://github.com/ericksonlopezf/dotnet-multitenancy).
7. **Level 6 — Full-Stack Assembly**: Explore the complete composition in [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) and [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app).

---

<a id="11-empirical-benchmarks--performance-grounding"></a>
## 11. Empirical Benchmarks & Performance Grounding

Performance claims in this ecosystem are bounded by reproducible benchmarks conducted in public repositories and verified test harnesses:

| Public Repository | Measured Operation | Benchmark Result | Baseline / Alternative | Measurement Harness |
| :--- | :--- | :---: | :---: | :--- |
| [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) | **PostgreSQL `UNNEST` Ingestion** *(Lab 02)* | **Up to 125,000 rows/sec** (15x speedup) | ~8,200 rows/sec (Single-row INSERTs) | PostgreSQL 17 on NVMe SSD, `EXPLAIN (ANALYZE, BUFFERS)` (10,000 rows in 12ms vs 180ms loop). |
| [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) | **Keyset Cursor Pagination** *(Lab 05)* | **0.31 ms** | ~460 ms (`OFFSET 1250000`) | Measured at depth 500,000 on 2.2M row table, composite B-Tree index on `(created_at, id)`. |
| [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) | **Result Pattern Memory & Latency** | **0 B heap allocation** | > 1.2 KB (Exception throw & stack unwinding) | BenchmarkDotNet: synchronous execution of `readonly struct Result<T>`. |
| [`dotnet-mapper`](https://github.com/ericksonlopezf/dotnet-mapper) | **Roslyn Source Generator Object Mapping** | **0 ns reflection overhead** | Dynamic reflection invokes in runtime | BenchmarkDotNet: compile-time generated C# mapping code without type inspection. |
| [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) | **CQRS In-Process Struct Pipeline Dispatch** | **0 B heap allocation · 0 ns reflection** | Dynamic reflection invocation & heap boxing | BenchmarkDotNet: compile-time Roslyn source-generated handler dispatch under Native AOT. |
| [`dotnet-concurrency`](https://github.com/ericksonlopezf/dotnet-concurrency) | **Optimistic Concurrency Control (OCC / CAS)** | **Single round-trip CAS** | Pessimistic table/row lock escalation | Multi-threaded race condition suite: atomic update `WHERE version = @ExpectedVersion`. |
| [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | **AES-256-GCM Envelope Encryption & Memory Safety** | **Zero-allocation buffers + ZeroMemory** | GC-managed buffers with memory dump risk | Cryptographic test suite with zero-allocation buffers and `CryptographicOperations.ZeroMemory`. |

> 🔬 *Review raw queries, execution plans, and reproducible scripts in [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab).*

---

<a id="12-testing--verification-standards"></a>
## 12. Testing & Verification Standards

Quality in EricksonLopez is an executable contract verified across multiple testing disciplines:

- **Strict Test Naming Standard**: All unit tests adhere to the Roy Osherove naming convention: `[UnitOfWork]_[ScenarioUnderTest]_[ExpectedBehavior]`.
- **Symmetric Test Suites**: Every production assembly is accompanied by a dedicated test suite verifying edge cases, nullability invariants, and failure modes.
- **Concurrency & Race Condition Suites**: Specialized test harnesses validate CAS loops and idempotency locks under high multi-threaded contention.
- **Mutation Testing**: Codebases are evaluated with Stryker.NET (`ADR-064`: `>= 90%` T0/T1, `>= 80%` T2/T3; repository configs enforce `95%`) to guarantee that test assertions actively validate domain logic rather than merely satisfying superficial code coverage percentages.
- **Architecture Validation**: Enforced via BCL `System.Reflection` architecture rules to ensure that inner layers never depend on outer layers.

---

<a id="13-native-aot--zero-reflection-mandate"></a>
## 13. Native AOT & Zero-Reflection Mandate

The entire .NET portfolio is designed for **Native AOT (Ahead-of-Time Compilation)**:

- `<EnableTrimAnalyzer>true</EnableTrimAnalyzer>` and `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>` are mandatory across all libraries.
- No unbounded reflection: Type resolution, object mapping, and serialization use Roslyn Source Generators or statically registered type handlers.
- Instant startup times and deterministic low-memory footprints suitable for containerized and serverless environments.

---

<a id="14-open-source-credibility--governance"></a>
## 14. Open Source Credibility & Governance

The ecosystem enforces standardized engineering hygiene across all repositories:

- 🛡️ **Cryptographic Signing**: Every production assembly is strong-name signed using `EricksonLopez.snk`.
- 🔤 **ASCII Identity Standard**: Consistent corporate identity metadata (`Erickson Lopez`, MIT License) avoiding cross-platform character encoding corruption.
- 📦 **Explicit Compiler & Import Pins**: `<LangVersion>14.0</LangVersion>`, `<AnalysisLevel>10.0-recommended</AnalysisLevel>`, `<ImplicitUsings>disable</ImplicitUsings>`, exact `Count == 1` top-level type per `.cs` file in `src/`, and zero `[Obsolete]` in `src/`.
- 📜 **Complete Governance**: Every repository contains `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and automated Dependabot configuration.

---

<a id="15-canonical-pinned-repositories"></a>
## 15. Canonical Pinned Repositories

For external auditors and engineers reviewing the ecosystem on GitHub, these 6 pinned repositories represent our core architectural pillars:

1. 📖 [**`engineering-handbook`**](https://github.com/ericksonlopezf/engineering-handbook) — Central normative architecture standards, rules, and decision records (ADRs).
2. 📦 [**`dotnet-result`**](https://github.com/ericksonlopezf/dotnet-result) — Foundational struct Result pattern for functional railway error handling (26,500+ family NuGet downloads).
3. 📦 [**`dotnet-mediator`**](https://github.com/ericksonlopezf/dotnet-mediator) — Zero-allocation, Native AOT in-process CQRS mediation engine.
4. 📦 [**`dotnet-outbox`**](https://github.com/ericksonlopezf/dotnet-outbox) — Enterprise transactional outbox and inbox engine for distributed consistency with PostgreSQL advisory lock sweeping.
5. 🏗️ [**`dotnet-enterprise-api`**](https://github.com/ericksonlopezf/dotnet-enterprise-api) — Production reference Clean Architecture REST API host.
6. 🔬 [**`postgresql-lab`**](https://github.com/ericksonlopezf/postgresql-lab) — Empirical PostgreSQL 17 performance lab with verifiable `EXPLAIN ANALYZE` benchmarks on 2.2M rows.

---

<a id="16-curated-repository-matrix"></a>
## 16. Curated Repository Matrix

The public repositories in the ecosystem, organized by architectural layer and reconciled with live NuGet metadata (**27 public MIT OSS libraries**, **343 published NuGet packages**, **343 Category A packable packages**):

| Repository | Role | Layer | Packages (Pub / Packable) | Language | Status |
| :--- | :--- | :---: | :---: | :--- | :---: |
| [`engineering-handbook`](https://github.com/ericksonlopezf/engineering-handbook) | Normative Architecture & ADRs | Transversal | 0 | Markdown | Active |
| [`ericksonlopezf`](https://github.com/ericksonlopezf/ericksonlopezf) | Ecosystem Public Gateway | Transversal | 0 | Markdown | Active |
| [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) | Struct Result & Error Descriptors | Tier 0 | 20 / 20 | C# / .NET 10 | Active |
| [`testing-patterns-dotnet`](https://github.com/ericksonlopezf/testing-patterns-dotnet) | Unit, Integration & Mutation Guide | Tier 0 | 0 | C# / .NET 10 | Active |
| [`dotnet-shared-kernel`](https://github.com/ericksonlopezf/dotnet-shared-kernel) | Core DDD Abstractions & Events | Tier 1 | 8 / 8 | C# / .NET 10 | Active |
| [`dotnet-domain-primitives`](https://github.com/ericksonlopezf/dotnet-domain-primitives) | Strongly-Typed IDs & Primitives | Tier 1 | 14 / 14 | C# / .NET 10 | Active |
| [`dotnet-value-objects`](https://github.com/ericksonlopezf/dotnet-value-objects) | Immutable Domain Value Objects | Tier 1 | 14 / 14 | C# / .NET 10 | Active |
| [`dotnet-specification`](https://github.com/ericksonlopezf/dotnet-specification) | Composable Business Specifications | Tier 1 | 17 / 17 | C# / .NET 10 | Active |
| [`dotnet-mapper`](https://github.com/ericksonlopezf/dotnet-mapper) | Source-Generated Object Mapping | Tier 2 | 7 / 7 | C# / .NET 10 | Active |
| [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) | Zero-Allocation CQRS & Validation | Tier 2 | 10 / 10 | C# / .NET 10 | Active |
| [`dotnet-events`](https://github.com/ericksonlopezf/dotnet-events) | Application Event Contracts | Tier 2 | 7 / 7 | C# / .NET 10 | Active |
| [`dotnet-dapper-extensions`](https://github.com/ericksonlopezf/dotnet-dapper-extensions) | Dapper Micro-ORM Unit of Work | Tier 3 | 12 / 12 | C# / .NET 10 | Active |
| [`dotnet-sql-builder`](https://github.com/ericksonlopezf/dotnet-sql-builder) | Type-Safe SQL Query Builder | Tier 3 | 16 / 16 | C# / .NET 10 | Active |
| [`dotnet-transaction`](https://github.com/ericksonlopezf/dotnet-transaction) | Explicit Relational Transactions | Tier 3 | 15 / 15 | C# / .NET 10 | Active |
| [`dotnet-pagination`](https://github.com/ericksonlopezf/dotnet-pagination) | Keyset & Cursor-Based Pagination | Tier 3 | 17 / 17 | C# / .NET 10 | Active |
| [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) | PostgreSQL 17 Performance Lab | Tier 3 | 0 | SQL | Active |
| [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) | Transactional Outbox & Inbox Engine | Tier 4 | 44 / 44 | C# / .NET 10 | Active |
| [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency) | Architectural Idempotency Engine | Tier 4 | 13 / 13 | C# / .NET 10 | Active |
| [`dotnet-concurrency`](https://github.com/ericksonlopezf/dotnet-concurrency) | OCC & CAS Concurrency Control | Tier 4 | 13 / 13 | C# / .NET 10 | Active |
| [`dotnet-distributedlock`](https://github.com/ericksonlopezf/dotnet-distributedlock) | Redis & PostgreSQL Distributed Locks| Tier 4 | 8 / 8 | C# / .NET 10 | Active |
| [`dotnet-multitenancy`](https://github.com/ericksonlopezf/dotnet-multitenancy) | Multi-Tenancy Isolation Engine | Tier 4 | 16 / 16 | C# / .NET 10 | Active |
| [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | Cryptographic Foundation, PKI, KMS | Tier 4 | 23 / 23 | C# / .NET 10 | Active |
| [`dotnet-resilience`](https://github.com/ericksonlopezf/dotnet-resilience) | Polly Resilience & Fault Tolerance | Tier 4 | 7 / 7 | C# / .NET 10 | Active |
| [`dotnet-auditing`](https://github.com/ericksonlopezf/dotnet-auditing) | Cryptographic Audit Trails | Tier 4 | 16 / 16 | C# / .NET 10 | Active |
| [`dotnet-messaging`](https://github.com/ericksonlopezf/dotnet-messaging) | Distributed Messaging Abstractions | Tier 4 | 12 / 12 | C# / .NET 10 | Active |
| [`dotnet-processes`](https://github.com/ericksonlopezf/dotnet-processes) | Distributed Saga & Process Manager | Tier 4 | 16 / 16 | C# / .NET 10 | Active |
| [`dotnet-caching`](https://github.com/ericksonlopezf/dotnet-caching) | Multi-Tier HybridCache + Redis | Tier 4 | 2 / 2 | C# / .NET 10 | Active |
| [`dotnet-ratelimiting`](https://github.com/ericksonlopezf/dotnet-ratelimiting) | Token Bucket Rate Limiting Engine | Tier 4 | 3 / 3 | C# / .NET 10 | Active |
| [`dotnet-webhooks`](https://github.com/ericksonlopezf/dotnet-webhooks) | Outbound Webhook Delivery Engine | Tier 4 | 4 / 4 | C# / .NET 10 | Active |
| [`dotnet-printing`](https://github.com/ericksonlopezf/dotnet-printing) | ESC/POS Thermal Printing Drivers | Tier 5 | 8 / 8 | C# / .NET 10 | Active |
| [`dotnet-xml`](https://github.com/ericksonlopezf/dotnet-xml) | Anti-XXE Hardened XML Validation | Tier 5 | 1 / 1 | C# / .NET 10 | Active |
| [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) | Clean Architecture Reference API Host | Tier 6 | 0 | C# / .NET 10 | Active |
| [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app) | Enterprise Angular 22 Signals SPA | Tier 6 | 0 | TypeScript | Active |
| [`CLINICAL-FRONT-YT`](https://github.com/ericksonlopezf/CLINICAL-FRONT-YT) | Forked Legacy Frontend Experiment | External | 0 | TypeScript | Fork / Archive |
| [`DapperUnitOfWork`](https://github.com/ericksonlopezf/DapperUnitOfWork) | Forked Unit of Work Demonstration | External | 0 | C# | Fork / Archive |
| [`guia-entrevistas-de-programacion`](https://github.com/ericksonlopezf/guia-entrevistas-de-programacion) | Forked Technical Interview Guide | External | 0 | Markdown | Fork / Archive |

> 📋 *For complete repository taxonomy, NuGet downloads, and dialect satellites, see [PUBLIC-ECOSYSTEM-INVENTORY.md](PUBLIC-ECOSYSTEM-INVENTORY.md).*

---

<a id="17-sponsoring--financial-support"></a>
## 17. Sponsoring & Financial Support

Maintaining **343 published packages** across **27 public MIT libraries**, continuous integration pipelines, and dedicated benchmark infrastructure requires ongoing investment. If this ecosystem provides value to your business or engineering projects, consider supporting its development:

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/GitHub_Sponsors-Support_the_Ecosystem-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ericksonlopezf)
[![PayPal](https://img.shields.io/badge/PayPal-Donate-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/ericksonlopezf)
[![Patreon](https://img.shields.io/badge/Patreon-Become_a_Patron-FF424D?style=for-the-badge&logo=patreon&logoColor=white)](https://patreon.com/ericksonlopezf)
[![Buy Me A Coffee](https://img.shields.io/badge/Buy_Me_A_Coffee-Support-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/ericksonlopezf)
[![Stripe](https://img.shields.io/badge/Stripe-Direct_Sponsorship-635BFF?style=for-the-badge&logo=stripe&logoColor=white)](https://buy.stripe.com/ericksonlopezf)

</div>

### Why Sponsor?
- ⚡ **Infrastructure Costs**: PostgreSQL 17 test clusters, NVMe benchmark hardware, and container registries.
- 📦 **Continuous Releases**: Pure .NET 10 LTS releases, C# 14, and ongoing Native AOT certification.
- 🛡️ **Security & Auditing**: Regular dependency audits, Stryker mutation gates (`ADR-064`), and CVE remediation across all 343 published packages.

---

<a id="18-verified-architecture-milestones"></a>
## 18. Verified Architecture Milestones

### Consolidated Ecosystem Standards
- [x] Standardize `<ImplicitUsings>disable</ImplicitUsings>`, `<LangVersion>14.0</LangVersion>`, `<AnalysisLevel>10.0-recommended</AnalysisLevel>`, and `Count == 1` type-per-file across all solutions.
- [x] Reconstruct the complete normative [Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook) with `HB-ADR-000`..`HB-ADR-011` (`ADR-043`) and runbooks.
- [x] Preserve strong-name assembly signing continuity across all 343 published packages (`EricksonLopez.snk` and preserved family keys).
- [x] Deliver `ADR-045`..`ADR-064` implementations: real Azure & HashiCorp Vault SDKs (`ADR-045`), saga relational projections (`ADR-046`), PKI OCSP/CRL/TSA (`ADR-047`), `EricksonLopez.Validation` (`ADR-048`), `HybridCache` multi-tenancy (`ADR-050`), PostgreSQL `UNNEST` audit batching (`ADR-051`), ZeroTrust PostgreSQL revocation (`ADR-052`), and Native AOT XmlDSig C14N (`ADR-054`).
- [x] Enforce Stryker.NET mutation gates (`ADR-064`) and `EnablePackageValidation` / `ApiCompat` across CI/CD release workflows.

---

<a id="19-contributing--licensing"></a>
## 19. Contributing & Licensing

All original libraries and applications in the EricksonLopez ecosystem are open-source software licensed under the **[MIT License](LICENSE)**.

Constructive technical dialogue, issue reporting, and architectural inquiries are welcome:
- Report defects or propose enhancements via GitHub **Issues** on the respective repository.
- Follow the guidelines codified in [`CONTRIBUTING.md`](https://github.com/ericksonlopezf/engineering-handbook/blob/main/CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](https://github.com/ericksonlopezf/engineering-handbook/blob/main/CODE_OF_CONDUCT.md).

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=100&section=footer" width="100%" alt="EricksonLopez Ecosystem Footer Graphic" />

**[Erickson Lopez](https://linkedin.com/in/ericksonlopezf)** · Principal Architect & OSS Maintainer  
*Codified in the [Engineering Handbook](https://github.com/ericksonlopezf/engineering-handbook) · Validated in the Code*

</div>

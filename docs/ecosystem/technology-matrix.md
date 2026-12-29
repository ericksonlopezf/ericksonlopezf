# TECHNOLOGY MATRIX — ERICKSONLOPEZ PLATFORM

> **Authority:** Ecosystem Technology Taxonomy & Support Levels  

---

| Technology | Ecosystem Role | Support Classification | Invariants & Notes |
| :--- | :--- | :---: | :--- |
| **.NET 10** | Primary Runtime | `CORE` | Global compilation target. Pure `net10.0` LTS runtime floor (`netstandard2.0` exclusively for Roslyn analyzers and source generators). |
| **C# 14 (`LangVersion=14.0`)** | Primary Language | `CORE` | Nullable enabled, `AnalysisLevel=10.0-recommended`, treat warnings as errors, explicit imports mandatory (`ImplicitUsings=disable`). |
| **PostgreSQL 17** | Primary Persistence | `CORE` | Dapper raw SQL, UNNEST bulk operations, native RLS multi-tenancy. |
| **Dapper** | Data Access Micro-ORM | `CORE` | Zero magic queries, custom type handlers, high throughput. |
| **Native AOT** | Compilation Pipeline | `CORE` | `IsAotCompatible=true`, `EnableTrimAnalyzer=true` enforced on all libraries. |
| **Roslyn Source Generators** | Metaprogramming | `CORE` | Incremental generators for Strong IDs, Mediator dispatch, and Mappers. |
| **Angular 22** | Frontend SPA | `SUPPORTED` | Standalone components, Signals reactivity, Tailwind CSS 4. |
| **TypeScript 5.x** | Frontend Language | `SUPPORTED` | Strict type checking, zero `any` policy. |
| **Tailwind CSS 4** | UI Styling | `SUPPORTED` | Utility-first CSS tokens, dark mode hierarchies. |
| **OpenTelemetry** | Observability | `SUPPORTED` | ActivitySource spans on Result, Mediator, Outbox, and Resilience. |
| **Polly v8** | Resilience Engine | `SUPPORTED` | Standard resilience pipelines integrated into Mediator behaviors. |
| **Redis** | Distributed Cache & Locks | `OPTIONAL` | L2 HybridCache provider and distributed cache backing. |
| **RabbitMQ / Kafka** | Message Brokers | `INTEGRATION` | Supported outbox dispatcher transports. |
| **AWS SQS / Azure Service Bus**| Cloud Messaging | `INTEGRATION` | Supported outbox dispatcher transports. |
| **Docker** | Containerization | `SUPPORTED` | Containerized integration test environments and local development. |
| **Testcontainers** | Integration Testing | `CORE` | Real PostgreSQL 17 test containers in integration test suites. |
| **Stryker.NET** | Mutation Testing | `CORE` | Mutation thresholds per `ADR-064` (`>= 90%` T0/T1, `>= 80%` T2/T3; repo configs enforce `95%`). |
| **Azure Key Vault SDK** | Enterprise Secret Store | `SUPPORTED` | Real `SecretClient` + `CryptographyClient` (`RsaOaep256`) implemented in `EricksonLopez.Security.Azure` (`ADR-045`). |
| **HashiCorp Vault SDK** | Enterprise Secret Store | `SUPPORTED` | Real HTTPS Transit/KV v2 client + `ZeroMemory` implemented in `EricksonLopez.Security.HashiCorpVault` (`ADR-045`). |
| **Entity Framework Core** | Relational ORM | `FORBIDDEN` | Banned by `HB-ADR-002` in favor of Dapper + Raw SQL for core transactional persistence. |
| **MediatR** | In-Process Mediator | `FORBIDDEN` | Banned by `HB-ADR-006` in favor of compile-time `EricksonLopez.Mediator`. |

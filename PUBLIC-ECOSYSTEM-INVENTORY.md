# PUBLIC ECOSYSTEM INVENTORY — CANONICAL GITHUB & NUGET REGISTRY

> **Authority:** Real GitHub Repositories Audit + Live NuGet API Verification  
> **Public MIT OSS Libraries:** 27 (+ 2 local-only unpublished Category B libraries)  
> **Total NuGet Packages Published:** 343 (343 Category A packable; 345 total packable incl. Category B)  
> **Live NuGet Downloads:** 196,761  
> **Target Framework:** .NET 10 / C# 14 / Native AOT / PostgreSQL 17  

---

## 1. Master Public Library & Reference Repository Inventory

| Repository | Published / Packable | Type | Status | Layer | Tier | NuGet Version | Candidate Version | AOT Status | License |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| [`dotnet-domain-primitives`](https://github.com/ericksonlopezf/dotnet-domain-primitives) | 14 / 14 | Core Library | `ACTIVE` | Domain | L0 | `4.0.0` | `4.0.0` | Partial | MIT |
| [`dotnet-events`](https://github.com/ericksonlopezf/dotnet-events) | 7 / 7 | Core Library | `ACTIVE` | Domain / Application | L0 | `3.0.0` | `3.0.0` | Full | MIT |
| [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) | 20 / 20 | Core Library | `ACTIVE` | Domain / Application | L0 | `4.0.0` | `4.0.0` | Partial | MIT |
| [`dotnet-shared-kernel`](https://github.com/ericksonlopezf/dotnet-shared-kernel) | 8 / 8 | Core Library | `ACTIVE` | Domain / Application | L1 | `5.0.0` | `5.0.0` | Partial | MIT |
| [`dotnet-specification`](https://github.com/ericksonlopezf/dotnet-specification) | 17 / 17 | Core Library | `ACTIVE` | Domain / Application | L1 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-value-objects`](https://github.com/ericksonlopezf/dotnet-value-objects) | 14 / 14 | Core Library | `ACTIVE` | Domain | L1 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-auditing`](https://github.com/ericksonlopezf/dotnet-auditing) | 16 / 16 | Core Library | `ACTIVE` | Cross-Cutting / Infrastructure | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-caching`](https://github.com/ericksonlopezf/dotnet-caching) | 2 / 2 | Core Library | `ACTIVE` | Application / Cross-Cutting | L2 | `2.0.0` | `2.0.0` | Partial | MIT |
| [`dotnet-concurrency`](https://github.com/ericksonlopezf/dotnet-concurrency) | 13 / 13 | Core Library | `ACTIVE` | Application / Infrastructure | L2 | `3.0.0` | `3.0.0` | Full | MIT |
| [`dotnet-distributedlock`](https://github.com/ericksonlopezf/dotnet-distributedlock) | 8 / 8 | Core Library | `ACTIVE` | Infrastructure / Cross-Cutting | L2 | `2.0.0` | `2.0.0` | Full | MIT |
| [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency) | 13 / 13 | Core Library | `ACTIVE` | Application / Infrastructure | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-mapper`](https://github.com/ericksonlopezf/dotnet-mapper) | 7 / 7 | Core Library | `ACTIVE` | Application / Cross-Cutting | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) | 10 / 10 | Core Library | `ACTIVE` | Application | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-multitenancy`](https://github.com/ericksonlopezf/dotnet-multitenancy) | 16 / 16 | Core Library | `ACTIVE` | Application / Infrastructure / Cross-Cutting | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-pagination`](https://github.com/ericksonlopezf/dotnet-pagination) | 17 / 17 | Core Library | `ACTIVE` | Application / Infrastructure | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-ratelimiting`](https://github.com/ericksonlopezf/dotnet-ratelimiting) | 3 / 3 | Core Library | `ACTIVE` | Cross-Cutting / Presentation | L2 | `2.0.0` | `2.0.0` | Full | MIT |
| [`dotnet-resilience`](https://github.com/ericksonlopezf/dotnet-resilience) | 7 / 7 | Core Library | `ACTIVE` | Cross-Cutting / Infrastructure | L2 | `3.0.0` | `3.0.0` | Full | MIT |
| [`dotnet-transaction`](https://github.com/ericksonlopezf/dotnet-transaction) | 15 / 15 | Core Library | `ACTIVE` | Application / Infrastructure | L2 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-dapper-extensions`](https://github.com/ericksonlopezf/dotnet-dapper-extensions) | 12 / 12 | Core Library | `ACTIVE` | Infrastructure | L3 | `3.0.0` | `3.0.0` | Incompatible | MIT |
| [`dotnet-messaging`](https://github.com/ericksonlopezf/dotnet-messaging) | 12 / 12 | Core Library | `ACTIVE` | Infrastructure | L3 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) | 44 / 44 | Core Library | `ACTIVE` | Application / Infrastructure | L3 | `4.0.0` | `4.0.0` | Partial | MIT |
| [`dotnet-printing`](https://github.com/ericksonlopezf/dotnet-printing) | 8 / 8 | Core Library | `ACTIVE` | Infrastructure | L3 | `2.0.0` | `2.0.0` | Partial | MIT |
| [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | 23 / 23 | Core Library | `ACTIVE` | Cross-Cutting / Infrastructure | L3 | `2.0.0` | `2.0.0` | Partial | MIT |
| [`dotnet-sql-builder`](https://github.com/ericksonlopezf/dotnet-sql-builder) | 16 / 16 | Core Library | `ACTIVE` | Infrastructure | L3 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-webhooks`](https://github.com/ericksonlopezf/dotnet-webhooks) | 4 / 4 | Core Library | `ACTIVE` | Infrastructure / Presentation | L3 | `2.0.0` | `2.0.0` | Full | MIT |
| [`dotnet-xml`](https://github.com/ericksonlopezf/dotnet-xml) | 1 / 1 | Core Library | `ACTIVE` | Infrastructure | L3 | `2.0.0` | `2.0.0` | Full | MIT |
| [`dotnet-processes`](https://github.com/ericksonlopezf/dotnet-processes) | 16 / 16 | Core Library | `ACTIVE` | Application / Infrastructure | L4 | `3.0.0` | `3.0.0` | Partial | MIT |
| [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) | 0 (Host) | Reference App | `ACTIVE` | Presentation | Tier 6 | *(non-packable)* | `2.0.0` | Enforced | MIT |
| [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app) | 0 (SPA) | Reference SPA | `ACTIVE` | Presentation | Tier 6 | *(npm)* | `22.0.0` | N/A (TS) | MIT |
| [`engineering-handbook`](https://github.com/ericksonlopezf/engineering-handbook) | 0 (Docs) | Documentation | `ACTIVE` | Transversal | All | *(N/A)* | `3.1.0` | N/A | MIT |
| [`ericksonlopezf`](https://github.com/ericksonlopezf/ericksonlopezf) | 0 (Docs) | Profile Portal | `ACTIVE` | Transversal | All | *(N/A)* | `3.1.0` | N/A | MIT |
| [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) | 0 (SQL) | Lab / Benchmarks | `ACTIVE` | Infrastructure | Tier 3 | *(N/A)* | `17.0.0` | N/A | MIT |
| [`testing-patterns-dotnet`](https://github.com/ericksonlopezf/testing-patterns-dotnet) | 0 (Guide) | Reference Guide | `ACTIVE` | Transversal | Tier 0 | *(N/A)* | `1.0.0` | N/A | MIT |

---

## 2. Local-Only Unpublished Repositories (Category B — Not Published on NuGet.org)

| Repository | Published / Packable | Maturity | `nugetVersion` | `localVersion` |
| :--- | :---: | :---: | :---: | :---: |
| `dotnet-ecosystem` | 0 / 1 | `Unpublished` | `null` | `1.0.0` |
| `dotnet-observability` | 0 / 1 | `Unpublished` | `null` | `1.0.0` |

---

## 3. Repository Classification Summary

- **Public MIT OSS Libraries (Category A):** 27 active repositories (343 published NuGet packages, 343 packable packages).
- **Local-Only Libraries (Category B):** 2 unpublished repositories (`dotnet-observability`, `dotnet-ecosystem`; `isPublished: false`, `nugetVersion: null`).
- **Reference Applications & Labs:** `dotnet-enterprise-api`, `angular-enterprise-app`, `postgresql-lab`, `testing-patterns-dotnet`.
- **Governance & Portal:** `engineering-handbook`, `ericksonlopezf`, `ericksonlopez-landing`.

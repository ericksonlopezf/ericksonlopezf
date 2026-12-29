# ECOSYSTEM CONSISTENCY MATRIX — TRACEABILITY RECONCILIATION

> **Authority:** Multi-Surface Truth Reconciliation (GitHub vs NuGet vs Handbook vs Code)  
> **Status:** AUDITED & RECONCILED  

---

| Entity / Area | GitHub Repository | NuGet Package | Engineering Handbook | Local Codebase | Consistency Status | Details & Action |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Result Pattern** | [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) | `EricksonLopez.Result` | `patterns/RESULT-RULEBOOK.md` | `dotnet-result/src` | `CONSISTENT` | Core foundation package. 100% aligned. |
| **Generic Result** | [`dotnet-result`](https://github.com/ericksonlopezf/dotnet-result) | `EricksonLopez.Result.Generic` | `patterns/RESULT-RULEBOOK.md` | `dotnet-result/src` | `CONSISTENT` | Covariant mapping, ValueTask combinators. |
| **Mediator Pattern** | [`dotnet-mediator`](https://github.com/ericksonlopezf/dotnet-mediator) | `EricksonLopez.Mediator` | `application/APPLICATION-RULEBOOK.md` | `dotnet-mediator/src` | `CONSISTENT` | Compile-time struct dispatch. MediatR eliminated. |
| **MediatR References** | [`ericksonlopezf`](https://github.com/ericksonlopezf/ericksonlopezf) | `N/A` | `architecture/ARCHITECTURE-RULES.md` | `None (Eliminated)` | `CONSISTENT` | Profile README reconciled to EricksonLopez.Mediator. |
| **Transactional Outbox** | [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) | `EricksonLopez.Outbox` | `outbox/OUTBOX-INBOX-RULEBOOK.md` | `dotnet-outbox/src` | `CONSISTENT` | Advisory lock sweeper with PostgreSQL. |
| **Transactional Inbox** | [`dotnet-outbox`](https://github.com/ericksonlopezf/dotnet-outbox) | `EricksonLopez.Inbox` | `outbox/OUTBOX-INBOX-RULEBOOK.md` | `dotnet-outbox/src` | `CONSISTENT` | Idempotent consumer deduplication. |
| **Optimistic Concurrency** | [`dotnet-concurrency`](https://github.com/ericksonlopezf/dotnet-concurrency) | `EricksonLopez.Concurrency` | `concurrency/ASYNC-CONCURRENCY-RULEBOOK.md` | `dotnet-concurrency/src` | `CONSISTENT` | IVersionedEntity and Dapper CAS extensions. |
| **Transactions & Savepoints** | [`dotnet-transaction`](https://github.com/ericksonlopezf/dotnet-transaction) | `EricksonLopez.Transaction` | `transactions/TRANSACTION-RULEBOOK.md` | `dotnet-transaction/src` | `CONSISTENT` | Savepoint semantics, auto-rollback on failure. |
| **Idempotency Core** | [`dotnet-idempotency`](https://github.com/ericksonlopezf/dotnet-idempotency) | `EricksonLopez.Idempotency` | `idempotency/IDEMPOTENCY-RULEBOOK.md` | `dotnet-idempotency/src` | `CONSISTENT` | SHA-256 fingerprinting, lease acquisition. |
| **Multi-Tenancy RLS** | [`dotnet-multitenancy`](https://github.com/ericksonlopezf/dotnet-multitenancy) | `EricksonLopez.MultiTenancy` | `multitenancy/MULTI-TENANCY-RULEBOOK.md` | `dotnet-multitenancy/src` | `CONSISTENT` | PostgreSQL native RLS, SET LOCAL app.current_tenant_id. |
| **PostgreSQL UNNEST Bulk** | [`dotnet-dapper-extensions`](https://github.com/ericksonlopezf/dotnet-dapper-extensions) | `EricksonLopez.DapperExtensions.PostgreSql` | `infrastructure/INFRASTRUCTURE-RULEBOOK.md` | `dotnet-dapper-extensions/src` | `CONSISTENT` | High-throughput array batch operations. |
| **Anti-XXE XML Validation** | [`dotnet-xml`](https://github.com/ericksonlopezf/dotnet-xml) | `EricksonLopez.Xml.Validation` | `security/SECURITY-ENGINEERING-HANDBOOK.md` | `dotnet-xml/src` | `CONSISTENT` | DtdProcessing.Prohibit, XmlResolver = null. |
| **SSRF & Private CIDR Defense** | [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | `EricksonLopez.Security.Network` | `security/SECURITY-ENGINEERING-HANDBOOK.md` | `dotnet-security/src` | `CONSISTENT` | SafeSocketsHttpHandler socket blocking. |
| **AES-256-GCM & ZeroMemory** | [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | `EricksonLopez.Security.Cryptography` | `security/SECURITY-ENGINEERING-HANDBOOK.md` | `dotnet-security/src` | `CONSISTENT` | Authenticated symmetric encryption with buffer wiping. |
| **Cloud Key Vault SDKs** | [`dotnet-security`](https://github.com/ericksonlopezf/dotnet-security) | `EricksonLopez.Security.Azure` / `.HashiCorpVault` | `ADR-045` (`CON-002`) | `dotnet-security/src` | `CONSISTENT` | Real `SecretClient`/`CryptographyClient` & HashiCorp Vault HTTPS API + `ZeroMemory` implemented (`ADR-045`). |
| **Thermal Printing ESC/POS** | [`dotnet-printing`](https://github.com/ericksonlopezf/dotnet-printing) | `EricksonLopez.Printing.EscPos` | `evidence/ECOSYSTEM-MASTER-INVENTORY.md` | `dotnet-printing/src` | `CONSISTENT` | Hardware command encoding and paper cut. |
| **Reference REST API** | [`dotnet-enterprise-api`](https://github.com/ericksonlopezf/dotnet-enterprise-api) | `N/A (Host)` | `principles/clean-architecture.md` | `dotnet-enterprise-api/src` | `CONSISTENT` | Clean Architecture reference API template. |
| **Enterprise SPA** | [`angular-enterprise-app`](https://github.com/ericksonlopezf/angular-enterprise-app) | `N/A (Frontend)` | `README.md` | `angular-enterprise-app/src` | `CONSISTENT` | Angular 22 Signals, Tailwind CSS 4. |
| **Performance Lab** | [`postgresql-lab`](https://github.com/ericksonlopezf/postgresql-lab) | `N/A (Lab)` | `evidence/EVIDENCE-CATALOG.md` | `postgresql-lab/src` | `CONSISTENT` | EXPLAIN ANALYZE benchmarks with 2.2M rows. |
| **Testing Reference** | [`testing-patterns-dotnet`](https://github.com/ericksonlopezf/testing-patterns-dotnet) | `N/A (Guide)` | `testing/TESTING-HANDBOOK.md` | `testing-patterns-dotnet/src` | `CONSISTENT` | Unit to Stryker mutation testing guide. |

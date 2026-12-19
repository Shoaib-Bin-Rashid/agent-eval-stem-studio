# Workshop & Tutorial Module Scaffolds (`HUMAN`-Gated Delivery)

> **Provenance Notice:** These 3 outlines are structural scaffolds only. Per `MERCOR_MAXIMUM_COVERAGE_PLAN.md`, human-led delivery, original narrative explanations, and student feedback records must be completed personally by Shoaib before claiming workshop delivery metrics.

## Module 1 — Discriminative Software Evaluation & Pass-Rate Blindness
- **Target Audience:** Final-year CS undergraduates & QA engineers.
- **Hands-On Lab:** Run `CodeJudge-Lab` (`50` tasks + `15` repo regression tasks), inspect why `96%` of subtly flawed patches pass naive unit tests, and write a fail-closed regression assertion.

## Module 2 — Multi-Tenant Web Security & Live Browser Verification
- **Target Audience:** Junior security analysts & backend developers.
- **Hands-On Lab:** Run `QA Acceptance Lab` (`57` tests incl. Playwright Chromium), demonstrate IDOR/BOLA tenant isolation, CSRF token enforcement, OWASP CSV neutralization, and live WSGI debugging.

## Module 3 — ACID Concurrency, Ordered Locking & Failure-Mode Testing
- **Target Audience:** Backend & SRE learners.
- **Hands-On Lab:** Run `Engineering Reliability Lab` against PostgreSQL 18 + Redis, trigger 20-thread bidirectional transfers without deadlocks, simulate Redis outage (`503 degraded` -> PG fallback -> `200 ok`), and run `pg_dump`/`psql` backup-restore parity checks.

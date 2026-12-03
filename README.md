# URL Shortener

A read-heavy URL shortening service built with **FastAPI**, **PostgreSQL** and **Redis**, with click analytics.

> 🚧 **Work in progress.** This project is built phase by phase. Every optimization is justified by measured numbers, not guesses. See [Status](#status).

## The Problem

Long URLs are hard to share, break in SMS and chats, and give you no insight into who clicked them. A URL shortener fixes this:

- Turns a long link into a short one (`sho.rt/aB3xK9`)
- Redirects visitors to the original URL
- Tracks clicks (time, referrer, user agent)
- Allows link expiry and deletion

## Why This Project Is Interesting

Creating a link is rare. Redirecting is extremely frequent, often **100:1 or more**. A naive implementation works fine with 100 rows and falls apart at millions of links and thousands of requests per second.

This project exists to **reproduce those failures and fix them**:

| Problem | Planned Solution |
|---|---|
| Slow lookups at scale | Indexing, `EXPLAIN ANALYZE` |
| Database hammered by repeated redirects | Redis cache-aside, negative caching |
| Cache stampede on hot keys | Locking / request coalescing / TTL jitter |
| Click tracking slows down redirects | Async event pipeline with batched writes |
| Slow analytics over huge tables | Cursor pagination, pre-aggregation, partitioning |
| Abuse and spam | Rate limiting, URL validation |

## Tech Stack

- **API:** Python, FastAPI, Pydantic
- **Database:** PostgreSQL, SQLAlchemy, Alembic
- **Cache / Queue:** Redis
- **Infra:** Docker, Docker Compose, GitHub Actions
- **Testing:** pytest, Locust (load testing)

## Architecture (planned)

```
Create:    Client → FastAPI → PostgreSQL

Redirect:  Client → FastAPI → Redis (hit → redirect)
                                 ↓ miss
                              PostgreSQL → fill cache → redirect
                     └→ click event → queue → worker → PostgreSQL (batched)

Analytics: Client → FastAPI → aggregated tables (cursor paginated)
```

## Status

- [ ] **Phase 1:** Core API: create link, redirect, tests
- [ ] **Phase 2:** Seed millions of rows, baseline load test
- [ ] **Phase 3:** Redis caching, stampede protection
- [ ] **Phase 4:** Async click analytics, cursor pagination
- [ ] **Phase 5:** Rate limiting, validation, metrics, CI

## Benchmarks

Results will be added after each phase.

| Phase | p50 | p95 | p99 | RPS |
|---|---|---|---|---|
| Baseline (no cache) | - | - | - | - |
| With Redis cache | - | - | - | - |
| With async analytics | - | - | - | - |

## Getting Started

> Setup instructions will be added once Phase 1 is complete.

```bash
git clone https://github.com/<your-username>/urlshortener.git
cd urlshortener
cp .env.example .env
docker compose up --build
```

## Design Decisions

Documented in [`docs/design.md`](docs/design.md) (coming soon): short code generation strategy, 301 vs 302 redirects, cache invalidation approach, and rejected alternatives.

## License

MIT
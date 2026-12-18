# BINGO | Server Manager

BINGO is a free, non-commercial project for managing and monitoring Linux servers from one dashboard. The current development build runs a FastAPI backend and PostgreSQL. It exposes two health checks. The dashboard and server management features are planned.

**Status** · Active development · **Hosting** · Self-hosted first · **License** · Pending selection

BINGO is not ready for production and has not undergone an independent security audit. The project plans no subscriptions, premium features or mandatory external AI services.

## Current implementation

| Component | What works locally |
| --- | --- |
| API | FastAPI served by Uvicorn in a container running as the bingo user |
| Database | PostgreSQL 17 with SQLAlchemy and Psycopg, connection pooling and a named data volume |
| Startup | Docker Compose waits for PostgreSQL readiness before starting the backend |
| Network | Backend published on host loopback at 127.0.0.1:8000. PostgreSQL has no published host port. |
| Automation | GitHub Actions workflow for tests, image build and container liveness checks. Publishing to GHCR is configured for pushes to main. |

### Health checks

| Request | Successful response | What it checks |
| --- | --- | --- |
| `GET /health` | `200 {"status":"ok"}` | The API can respond independently of PostgreSQL. Docker uses this route for backend liveness. |
| `GET /health/database` | `200 {"status":"ok","database":"connected"}` | The backend can obtain a connection and run `SELECT 1`. |

The database route returns `503 {"detail":"Database unavailable"}` when SQLAlchemy raises a database error. A successful response leaves application tables, write permissions and migrations untested.

### Local development

Use Docker Engine with Docker Compose from the repository root. The tested environment was Ubuntu under WSL2. For a new development database, set a unique, nonempty `POSTGRES_PASSWORD` in an untracked root `.env` file. Keep its value out of Git, logs and screenshots.

Compose uses the named volume `postgres_data`. If it already contains a database, use its existing credentials. Changing the environment variable alone does not rotate an initialized database password.

To build and start the local services, run `docker compose up -d --build`. This can recreate containers. Check service health with `docker compose ps`, then request both routes at `http://127.0.0.1:8000`.

For local tests, use a Python 3.12 virtual environment. Install `backend/requirements-dev.txt` with pip and run `python -m pytest -v` from the repository root.

### Verification and limits

- Three local tests passed after the backend rebase. They cover liveness and mocked database success and failure.
- The rebuilt development containers passed live checks on both routes. An earlier controlled PostgreSQL stop and start produced 200 → 503 → 200 on the database route. The backend stayed responsive without a container restart.
- The current CI container check covers API liveness. It does not exercise a live PostgreSQL outage or the Compose stack. CI execution for the latest backend changes remains unverified.
- A named volume is configured. Persistence across recreation, backup restoration and failover still require separate validation.

## Architecture and release order

The first release targets a responsive web application and an installable PWA, including iOS. Windows EXE follows. The clients will share frontend code where feasible and use one backend codebase.

| Platform | Delivery plan |
| --- | --- |
| Web and PWA | First release priority |
| Windows EXE | Next distribution target |
| Windows MSI, Android APK, macOS, Linux desktop and native iOS | Deferred, with no platform-specific development or release pipelines planned for now |

Linux remains the primary backend and managed-server target.

### Planned architecture

```mermaid
flowchart TD
    Web[Web and PWA] --> API[Self-hosted API]
    Win[Windows EXE] --> API
    API --> DB[(PostgreSQL)]
    API --> Secrets[Credential management]
    API --> Jobs[Monitoring and management]
    Jobs --> Servers[Managed Linux servers]
```

The backend will run on user-controlled infrastructure. Monitoring should continue when clients close, while the backend and required network connections remain available. The design keeps logs, metrics, configuration and credentials under user control by default. Storage limits and retention policies are still open.

Centralized hosting is a future option. Multi-tenancy and tenant isolation are outside the initial scope.

## Development roadmap

| Phase | Scope | Progress |
| --- | --- | --- |
| 1 | FastAPI, containerization and CI | Local foundation validated, updated CI run pending |
| 2 | PostgreSQL and persistent storage | Connectivity verified. Models, migrations and restore tests pending |
| 3 | Authentication, authorization and credential protection | Planned |
| 4 | SSH connectivity and Linux server management | Planned |
| 5 | Agent-based and agentless monitoring, history, alerts and diagnostics | Planned |
| 6 | Shared frontend, accessibility and API integration | Design work started, implementation pending |
| 7 | Web and PWA release followed by Windows EXE | Planned |
| 8 | Infrastructure automation and orchestration | Under evaluation |
| 9 | Security, reliability and performance validation | Formal validation pending |

Monitoring plans include CPU, memory, disk, network, processes, availability, logs, configurable alerts and rule-based diagnostics. Backup management and configurable retention are also planned.

## Security and privacy

**Development limitation.** The current Compose configuration uses the PostgreSQL initialization role for the application. Separate bootstrap and least-privilege application roles before deployment. Existing volumes require a deliberate privilege migration.

Planned controls include the following.

- Hash account passwords with Argon2id. Implement authorization, two-factor authentication, email OTP, CAPTCHA and rate limiting.
- Protect stored SSH credentials, verify host keys and encrypt network traffic.
- Apply network isolation, restrict access, redact sensitive log values and record security events.
- Scan dependencies, images and source history for vulnerabilities or exposed secrets.
- Support account and personal data deletion, configurable retention and minimal tracking.

Cloudflare Tunnel, Zero Trust Access, Turnstile and DDoS protection are optional candidates. Application authentication and authorization remain necessary. These controls are design goals pending implementation and testing.

## Technology evaluation

| Area | Candidates |
| --- | --- |
| Migrations and SSH | Alembic (dependency included, migrations pending), Paramiko |
| Frontend and packaging | React, TypeScript, Vite, Tailwind CSS, Tauri 2 |
| API communication | REST, gRPC |
| Infrastructure | Terraform, Ansible, Kubernetes, K3s, Helm |
| Observability | Prometheus, Grafana, Loki, Alloy, Alertmanager |
| Secrets and scanning | HashiCorp Vault, Trivy, Gitleaks |
| Load testing | k6 |

Technology choices remain subject to testing and approval.

## Accessibility and capacity

The frontend targets WCAG 2.2 Level AA, including keyboard navigation, screen reader support, accessible forms, appropriate contrast, responsive layouts and reduced motion. Compliance has not been validated.

Capacity depends on server count, polling intervals, log volume, retention, concurrent clients and available resources. Preliminary research targets for future centralized hosting are 1,000 registered users, 100 concurrent users and 3,000 monitored servers. These figures are untested and carry no capacity guarantee.

## Engineering practices

Keep architecture decisions, deployment guidance, troubleshooting notes, threat models, test evidence and known limitations alongside the implementation. Prefer incremental changes and minimal dependencies. Review AI-assisted code manually and verify behavior before claiming support.

## Author

**Meead Ahmadi**

[miaad.ahmadi5440@gmail.com](mailto:miaad.ahmadi5440@gmail.com)

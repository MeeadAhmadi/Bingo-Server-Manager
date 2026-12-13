# BINGO | Server Manager

BINGO is a free, self-hosted Linux server management and
monitoring application, built as a personal DevOps project.

The goal is to manage, monitor and troubleshoot Linux servers
from a single interface while keeping data and infrastructure
under the user's control.

## Features

- SSH-based server management
- 24/7 resource and availability monitoring
- CPU, memory, disk and network statistics
- Process monitoring and system logs
- Alerts and rule-based diagnostics
- Backup and recovery management
- Secure authentication with 2FA and CAPTCHA
- Agent-based and agentless monitoring

These features are being developed incrementally.

## Architecture

BINGO follows a self-hosted-first architecture.

Users deploy the backend on their own infrastructure.
Monitoring continues independently of client applications,
as long as the backend and network remain available.

Logs, metrics, configurations and credentials remain
on user-controlled infrastructure by default.

Cloudflare Tunnel and Zero Trust Access are planned
for optional secure remote access.

## Supported Platforms (Planned)

- Web Browser
- iOS PWA
- Windows EXE

Other desktop and mobile platforms are deferred.

## Tech Stack

### Current Foundation

- Python, FastAPI
- PostgreSQL, SQLAlchemy
- Docker, Docker Compose
- GitHub Actions, GHCR
- Pytest

### Planned & Under Evaluation

- React, TypeScript, Vite, Tailwind CSS
- Tauri 2
- Alembic, Paramiko
- Terraform, Ansible
- Kubernetes, K3s, Helm
- Prometheus, Grafana
- Loki, Alloy, Alertmanager
- HashiCorp Vault
- Cloudflare Tunnel, Zero Trust, Turnstile
- Trivy, Gitleaks
- k6

## Development Status

- [x] FastAPI backend foundation
- [x] Docker containerization
- [x] Docker Compose
- [x] GitHub Actions CI pipeline
- [x] GitHub Container Registry
- [x] PostgreSQL integration
- [x] Persistent database storage
- [x] API health checks
- [x] Database failure handling
- [ ] Database recovery validation
- [ ] Database migrations
- [ ] Authentication and access control
- [ ] SSH and server management
- [ ] Monitoring and observability
- [ ] Frontend and PWA
- [ ] Windows application
- [ ] Secure self-hosted deployment
- [ ] Infrastructure automation
- [ ] Kubernetes deployment
- [ ] Security and load testing

## Security

Planned security measures include:

- Password hashing with Argon2id
- Two-factor authentication and email OTP
- CAPTCHA and rate limiting
- SSH host key verification
- Secure credential storage
- Network isolation
- Dependency and container scanning
- Optional Cloudflare DDoS protection

## Project Principles

- Free and non-commercial
- Self-hosted first
- User-owned data
- No subscriptions or premium features
- No mandatory external AI services
- Practical implementation over theoretical demonstrations

## Author

Mohammad Ahmadi

Personal engineering project focused on Software Engineering,
DevOps, DevSecOps and Site Reliability Engineering.

Developed with AI assistance, human oversight and manual testing.

Currently under active development.
Not production-ready or independently security-audited.

License: Pending.
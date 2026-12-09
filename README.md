Bingo Server Manager

Bingo is a free Linux server management and monitoring application built as a personal DevOps engineering project.

The goal is to manage multiple Linux servers from a single dashboard without relying on commercial monitoring platforms.

Features

* SSH-based server management
* 24/7 CPU, RAM, disk and network monitoring
* Server availability and uptime tracking
* Monitoring history and alerts
* Agent-based and agentless monitoring
* Windows desktop application with future Android and iOS support

Tech Stack

Layer	Technologies
Backend	Python, FastAPI
Database	PostgreSQL, SQLAlchemy, Alembic
Desktop	PySide6, PyInstaller
Containers	Docker, Docker Compose, GHCR
CI/CD	GitHub Actions, Pytest
Infrastructure	Terraform, Ansible
Orchestration	Kubernetes, K3s, Helm
Monitoring	Prometheus, Grafana, Loki, Alloy, Alertmanager
Security	HashiCorp Vault, Trivy, Gitleaks
Load Testing	k6

Development Status

* [x]	FastAPI backend foundation
* [x]	Docker and Docker Compose
* [x]	Automated CI pipeline
* [x]	Private container registry
* [x]	PostgreSQL integration
* [x]	Health checks and database failure handling
* [ ]	Database models and migrations
* [ ]	Authentication and SSH management
* [ ]	Monitoring and alerting
* [ ]	Windows desktop application
* [ ]	Infrastructure automation and Kubernetes
* [ ]	Load testing
* [ ]	Mobile applications

Design Targets

Designed for horizontal scaling, with a target capacity of 1,000 users, 100 concurrent users and 3,000 monitored servers. These targets have not yet been validated through load testing.

About

Developed by Mohammad Ahmadi as a non-commercial project focused on practical DevOps, infrastructure automation and reliability engineering.

AI-assisted development with manual testing. Not independently security-audited.
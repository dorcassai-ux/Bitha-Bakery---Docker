# BITHA Bakery — Dockerised Web App with CI/CD on AWS

A bakery ordering web app (Flask + MySQL) packaged with Docker, deployed to AWS EC2, and shipped automatically by a GitHub Actions pipeline with CloudWatch monitoring.

## Features

- Product catalogue, customer ordering, login, and an owner dashboard
- REST API (`/api/products`, `/api/orders`, `/api/login`, …)
- Containerised with Docker and Docker Compose (web app + MySQL 8.0)
- CI/CD: test → build → deploy on every push to `main`
- Keyless AWS authentication from GitHub using OIDC (no stored access keys)
- Monitoring with CloudWatch metrics and a CPU alarm with SNS email alerts

## Architecture

```
GitHub push → GitHub Actions (test, build) → OIDC → IAM role → SSM → EC2 (Docker Compose) → CloudWatch
```

| Layer | Tool |
|---|---|
| App | Python 3.12, Flask, gunicorn |
| Database | MySQL 8.0 (Compose) · Amazon RDS MySQL (`bitha-database`) |
| Containers | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Cloud | EC2 (Amazon Linux 2023), IAM, SSM, RDS, CloudWatch, SNS — `eu-north-1` |

## Setup

```bash
git clone git@github.com:dorcassai-ux/Bitha-Bakery---Docker.git
cd Bitha-Bakery---Docker
cp .env.example .env        # then edit .env with your own values
docker compose up -d --build
```

The app is served at `http://localhost:5001`.

## Verify

```bash
docker compose ps                         # both containers Up, database Healthy
curl http://localhost:5001/api/products   # returns the product list as JSON
docker compose logs --tail=20 webapp      # gunicorn listening on 0.0.0.0:5000
python -m unittest test_app -v            # runs the 5 unit tests
```

![Containers running](screenshots/04-containers-running.png)

![API response](screenshots/05-api-products-response.png)

## CI/CD

`.github/workflows/ci.yml` runs on every push to `main`:

1. **Test and Build Docker Image** — runs the unit tests and builds the image
2. **Deploy to EC2** — assumes an IAM role through OIDC, then deploys to the instance with AWS Systems Manager (SSM)

![Pipeline](screenshots/12-github-actions-pipeline-overview.png)

## Monitoring

CloudWatch tracks CPU and network metrics for the EC2 instance. The `BithaBakery-High-CPU-Alarm` alarm triggers when CPU is above 70% for 2 datapoints within 10 minutes and notifies by email through SNS.

![CloudWatch](screenshots/14-cloudwatch-ec2-monitoring.png)

## Security

- `.env` is git-ignored; only `.env.example` is committed
- GitHub authenticates to AWS with short-lived OIDC credentials, not stored keys
- The deploy role is limited to a single SSM deployment policy

## Documentation

Full step-by-step documentation with all screenshots is in `docs/`.

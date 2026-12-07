# BITHA Bakery

A bakery ordering web app, containerised with Docker, deployed to AWS and released automatically with GitHub Actions. Final capstone for the Codomax Digital internship.

**Live site:** http://51.20.131.99

![Live site](screenshots/51-the-live-bitha-menu.png)

## Architecture

![Architecture](screenshots/01-bitha-bakery-cloud-docker-ci-cd-and-monitoring-architecture.png)

## Features

- Menu with categories, search and a tray
- Customer registration and login, and order placement
- Owner dashboard to add and edit products and approve orders
- REST API (`/api/products`, `/api/orders`, `/api/login`, `/api/register`)
- Docker and Docker Compose setup
- CI/CD: test, build and deploy on every push to `main`
- Keyless AWS access from GitHub using OIDC
- Monitoring with CloudWatch metrics, logs and CPU alarms with email alerts

## Tech stack

| Layer | Technology |
|---|---|
| App | Python 3.12, Flask, gunicorn |
| Web server | nginx (reverse proxy) |
| Database | Amazon RDS MySQL (MySQL 8.0 container for local runs) |
| Containers | Docker, Docker Compose |
| CI/CD | GitHub Actions, unittest, Docker Buildx |
| Cloud | EC2, RDS, S3, IAM, SSM, CloudWatch, SNS (eu-north-1) |

## Run locally

```bash
git clone https://github.com/dorcassai-ux/Bitha-Bakery---Docker.git
cd Bitha-Bakery---Docker
cp _.env.example .env     # fill in your own values
docker compose up -d --build
```

Open http://localhost:5000.

## Verify

```bash
python -m unittest test_app -v            # 5 tests pass
docker compose ps                         # containers up, database healthy
curl http://localhost:5001/api/products   # on the EC2 server
docker compose logs --tail=20 webapp
```

![Containers running](screenshots/34-docker-compose-ps-and-the-home-page-served-on-port-5001.png)

## CI/CD

`.github/workflows/ci.yml` runs on every push to `main`:

1. **Test and Build Docker Image**: runs the tests and builds the image
2. **Deploy to EC2**: assumes an IAM role through OIDC, then deploys through AWS Systems Manager

![Pipeline run](screenshots/41-github-actions-run-17-both-jobs-succeeded.png)

## Monitoring

CloudWatch tracks CPU and network metrics, nginx access and error logs, and two CPU alarms. `BithaBakery-High-CPU-Alarm` notifies by email through SNS.

![CloudWatch metrics](screenshots/43-cloudwatch-ec2-metrics-cpu-utilisation-network-and-cpu-credi.png)

![CPU alarm](screenshots/47-the-high-cpu-alarm-with-its-sns-action.png)

## Security

- `.env` is git-ignored and docker-ignored; only the example file is committed
- No AWS access keys in GitHub; the deploy role has one SSM policy
- The database accepts connections from the EC2 instance only

## Documentation

- Full project documentation with all 56 screenshots: `docs/BITHA_Bakery_Final_Capstone_Documentation.docx`
- Editable architecture diagram: `docs/BITHA_Bakery_Architecture.drawio`
- All screenshots: `screenshots/`

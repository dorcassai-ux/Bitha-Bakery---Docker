# BITHA Bakery

A bakery ordering web app, containerised with Docker, deployed to AWS and released automatically with GitHub Actions. Final capstone for the Codomax Digital internship.

**Live site:** http://51.20.131.99

![Architecture](screenshots/architecture.png)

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

Open http://localhost:5000 (or the port set in `docker-compose.yml`).

## Verify

```bash
python -m unittest test_app -v            # 5 tests pass
docker compose ps                         # containers up, database healthy
curl http://localhost:5001/api/products   # on the EC2 server
docker compose logs --tail=20 webapp
```

## CI/CD

`.github/workflows/ci.yml` runs on every push to `main`:

1. **Test and Build Docker Image**: runs the tests and builds the image
2. **Deploy to EC2**: assumes an IAM role through OIDC, then deploys through AWS Systems Manager

![Pipeline run](screenshots/pipeline-run.png)

## Monitoring

CloudWatch tracks CPU and network metrics, nginx access and error logs, and two CPU alarms. `BithaBakery-High-CPU-Alarm` notifies by email through SNS.

![CloudWatch](screenshots/cloudwatch.png)

## Security

- `.env` is git-ignored and docker-ignored; only the example file is committed
- No AWS access keys in GitHub; the deploy role has one SSM policy
- The database accepts connections from the EC2 instance only

## Documentation

Full project documentation: `docs/BITHA_Bakery_Final_Capstone_Documentation.docx`. The editable architecture diagram is `docs/BITHA_Bakery_Architecture.drawio`.

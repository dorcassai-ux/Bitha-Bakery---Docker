# BITHA Bakery — CI/CD & Monitoring

Automated test, build and deployment pipeline for the BITHA Bakery Flask web app, with monitoring on AWS. Built for Codomax Digital Module 05: DevOps, CI/CD & Monitoring.

## Pipeline

```
GitHub → Build → Test → Docker → Deploy → Monitor
```

![Pipeline](screenshots/01-ci-cd-pipeline-diagram.png)

| Stage | What happens | Tool |
|---|---|---|
| GitHub | A push to `main` starts the workflow | GitHub Actions |
| Build | Checks out the code, sets up Python, installs dependencies | GitHub Actions, pip |
| Test | Runs the 5 automated tests | Python `unittest` |
| Docker | Builds the application image (not pushed to a registry) | Docker Buildx |
| Deploy | Assumes an IAM role through OIDC and runs the deploy commands on EC2 | IAM, OIDC, SSM |
| Monitor | CPU and network metrics, CPU alarm, container logs | CloudWatch, SNS, Docker Compose |

## Features

- Automated testing on every push
- Docker image build verified in the pipeline
- Deployment to EC2 through AWS Systems Manager, with no SSH from the pipeline
- Keyless AWS authentication with GitHub OIDC (no stored access keys)
- Configuration kept in a git-ignored `.env`
- CloudWatch dashboard and CPU alarm with email notification

## Workflow

The workflow is defined in `.github/workflows/ci.yml` (**BITHA Bakery CI**) and has two jobs:

1. **Test and Build Docker Image**: installs dependencies, runs the tests, builds the image
2. **Deploy to EC2**: checks the repository and branch, connects to AWS with OIDC, then deploys

Deployment commands run on the instance:

```bash
cd /home/ec2-user/Bitha-Bakery---Docker
git pull origin main
docker compose up -d --build
docker compose ps
```

![Pipeline run](screenshots/08-github-actions-pipeline-success.png)

## Setup

1. Add the GitHub OIDC identity provider in IAM (`token.actions.githubusercontent.com`, audience `sts.amazonaws.com`).
2. Create the deploy role `GitHubActionsBithaBakeryDeployRole`, trusted by this repository only, with an inline policy allowing SSM deployment commands.
3. Attach an instance role with `AmazonSSMManagedInstanceCore` to the EC2 instance and make sure the SSM agent is running.
4. Create the `.env` file on the instance from `.env.example` and set `SECRET_KEY`, `DB_HOST`, `DB_USER`, `DB_PASSWORD` and `DB_NAME` (the RDS master user and its password).
5. Push to `main`.

## Verification

```bash
python -m unittest test_app -v            # 5 tests pass
docker compose ps                         # containers up, database healthy
curl http://localhost:5001/api/products   # returns product records
docker compose logs --tail=20 webapp      # gunicorn listening on 0.0.0.0:5000
git check-ignore .env                     # .env is ignored
```

## Monitoring

- **CloudWatch metrics** for the EC2 instance: CPU utilisation, network in/out, CPU credits
- **Alarm** `BithaBakery-High-CPU-Alarm`: CPUUtilization above 70 for 2 datapoints within 10 minutes, notifies by email through SNS
- **Logs**: `docker compose logs -f`

![CloudWatch](screenshots/20-cloudwatch-cpu-utilization.png)

![Alarm](screenshots/21-cloudwatch-high-cpu-alarm.png)

## Security

- `.env` is never committed
- Temporary credentials through OIDC, one-hour maximum session
- Deploy role limited to one SSM policy

## Documentation

Full write-up with all screenshots: [`docs/BITHA_Bakery_Module_05_DevOps_CICD_Monitoring_Documentation.pdf`](docs/BITHA_Bakery_Module_05_DevOps_CICD_Monitoring_Documentation.pdf)

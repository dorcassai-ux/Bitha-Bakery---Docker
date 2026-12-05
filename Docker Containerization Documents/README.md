# BITHA Bakery: Docker & Containerization

A Flask web app for an online bakery, containerized with Docker and Docker Compose. The app and its MySQL database each run in their own container.
Built for the Codomax Digital internship, Module 04 (Docker & Containerization).

## Architecture

```
Browser -> localhost:5000 -> webapp container (gunicorn + Flask) -> database container (MySQL 8.0)
                                                                          |
                                                                  bakery-data volume
```

## Features
- Python 3.12 slim image running the app with gunicorn
- MySQL 8.0 container with a named volume, so data outlives the container
- Health check: the app starts only after the database is healthy
- Secrets come from a `.env` file and are kept out of the image with `.dockerignore`

## Quick start

Requirements: Docker Desktop.

1. Create a `.env` file in the project folder:

   | Variable | Purpose |
   |---|---|
   | `SECRET_KEY` | Signs login sessions |
   | `DB_HOST` | `database` (the Compose service name) |
   | `DB_USER`, `DB_PASSWORD`, `DB_NAME` | Database login and name |
   | `MYSQL_ROOT_PASSWORD` | MySQL root password |
   | `COOKIE_SECURE` | `false` while using plain HTTP |

2. Build and start the containers:
   ```bash
   docker compose up -d --build
   ```
3. Open http://localhost:5000

## Useful commands

| Command | What it does |
|---|---|
| `docker compose ps` | Shows the running containers |
| `docker compose logs -f` | Follows the logs |
| `docker compose restart` | Restarts both containers |
| `docker compose down` | Stops and removes the containers; the volume keeps the data |
| `docker compose down -v` | Also deletes the volume and its data |

## Verification
- `docker ps` shows `webapp-1` and `database-1`, with the database marked healthy
- Port 5000 is published; MySQL's port 3306 is not published to the host
- The menu loads at http://localhost:5000

![App running](screenshots/10-app-running-on-localhost.png)
![Containers and network](screenshots/07-docker-network-and-ps.png)
![Dockerfile](screenshots/01-dockerfile.png)

## Documentation
Full write-up with all screenshots: [docs/Docker_Containerization_Documentation.docx](docs/Docker_Containerization_Documentation.docx)

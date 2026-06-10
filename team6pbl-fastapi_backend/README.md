# Real Estate AI Platform

AI-powered real estate valuation platform.

This repository contains:

- React frontend
- Spring Boot backend
- Python FastAPI ML service
- PostgreSQL
- Redis
- RedisInsight GUI
- RabbitMQ
- MinIO object storage
- Nginx reverse proxy

## Read This First

YOU NEED DOCKER INSTALLED.

Install Docker Desktop:

https://www.docker.com/products/docker-desktop/

YOU NEED DOCKER RUNNING.

Open Docker Desktop and wait until it says Docker is running.

YOU NEED DOCKER CLI ACCESSIBLE.

Check it:

```bash
docker --version
docker compose version
```

Both commands must work.

YOU NEED TO RUN COMMANDS FROM THE MAIN PROJECT CATALOG.

Main catalog means this folder:

```bash
real-estate-ai-platform
```

Go there before running Docker commands:

```bash
cd <main folder name>
```

If your folder is somewhere else, go to that folder.

Example:

```bash
cd /Users/jan/PBL/real-estate-ai-platform
```

## Start Everything

Run this from the main project catalog:

```bash
cp .env.example .env
docker compose up --build
```

Wait. The first start can take several minutes because Docker has to build frontend, backend, and ML service images.

## Start In Background

Run this from the main project catalog:

```bash
docker compose up -d --build
```

Check containers:

```bash
docker compose ps
```

Stop everything:

```bash
docker compose down
```

## Service Links

Frontend app:

http://localhost:5173

Backend health:

http://localhost:8080/actuator/health

Mock real estate form:

http://localhost:8000/api/v1/mock/real-estate/form

Redis GUI:

http://localhost:5540

RabbitMQ GUI:

http://localhost:15672

MinIO console:

http://localhost:9001

Nginx reverse proxy:

http://localhost:8081

## Login Details

RabbitMQ:

```text
username: estate_ai
password: estate_ai_password
```

RedisInsight / Redis GUI:

When adding Redis database in RedisInsight, use:

```text
Host: redis
Port: 6379
Username: empty
Password: empty
```

Do not open Redis at `http://localhost:6379`. Redis is not a website. Use RedisInsight at:

http://localhost:5540

MinIO:

```text
username: estate_ai
password: estate_ai_password
bucket: property-images
```

## How To Work On It

### Normal Docker Development

Use this if you just want everything running:

```bash
cd real-estate-ai-platform
docker compose up --build
```

Edit files. Restart Docker if needed:

```bash
docker compose down
docker compose up --build
```

### Frontend Development

Install Node dependencies:

```bash
cd apps/frontend
npm install
```

Run frontend locally:

```bash
npm run dev
```

Frontend local URL:

http://localhost:5173

Check frontend:

```bash
npm run lint
npm run build
```

### Backend Development

Run backend with Gradle:

```bash
cd apps/backend
./gradlew bootRun
```

Run backend tests:

```bash
./gradlew test
```

If local Gradle is not installed, `./gradlew` tries to use Docker.

### ML Service Development

Create Python environment:

```bash
cd apps/ml-service
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run ML service:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Run ML tests:

```bash
pytest
```

## Test Everything

Run this from the main project catalog:

```bash
./infra/scripts/test-all.sh
```

This checks:

- frontend lint
- frontend build
- backend tests
- ML tests

Backend tests require Docker or local Gradle.

## Test Prediction Manually

Backend prediction endpoint:

```bash
curl -X POST http://localhost:8080/api/v1/predictions \
  -H "Content-Type: application/json" \
  -d '{"address":"10 Market Street","city":"Warsaw","country":"PL","areaSqm":70,"rooms":3,"yearBuilt":2015,"imageUrls":[]}'
```

ML service prediction endpoint:

```bash
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"address":"10 Market Street","city":"Warsaw","country":"PL","area_sqm":70,"rooms":3,"year_built":2015,"image_urls":[]}'
```

## Common Problems

### Docker command not found

Docker is not installed or terminal cannot see it.

Install Docker Desktop and restart terminal.

### Cannot connect to Docker daemon

Docker Desktop is not running.

Open Docker Desktop and wait.

### Port already in use

Something else is using the same port.

Check the ports in `.env`:

```text
FRONTEND_PORT=5173
BACKEND_PORT=8080
ML_SERVICE_PORT=8000
REDIS_PORT=6379
REDISINSIGHT_PORT=5540
RABBITMQ_PORT=5672
RABBITMQ_MANAGEMENT_PORT=15672
MINIO_API_PORT=9000
MINIO_CONSOLE_PORT=9001
POSTGRES_PORT=5432
```

Change the port and restart Docker.

`.env` is ignored by Git.

# Banking API DevOps Project

## 1. Project Overview

This project demonstrates an end-to-end DevOps workflow
for a Python FastAPI-based Banking REST API.

The application is containerized using Docker, integrated
with GitHub Actions for Continuous Integration, published
to GitHub Container Registry (GHCR), and deployed on Kubernetes.

The project also demonstrates Kubernetes scaling,
health checks, rolling updates, rollback, and troubleshooting.

This is a personal learning project using synthetic banking data.

## 2. Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.13 | Application development |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| Git | Version control |
| GitHub | Source code repository |
| Docker | Containerization |
| GitHub Actions | CI automation |
| GHCR | Docker image registry |
| Kubernetes | Container orchestration |
| KodeKloud | Browser-based Kubernetes labs |

## 3. Architecture

Application delivery workflow:

Developer
    |
    v
Git Repository
    |
    v
GitHub Actions
    |
    +-- Install Python dependencies
    |
    +-- Execute API health test
    |
    +-- Build Docker image
    |
    v
GitHub Container Registry
    |
    v
Manual Kubernetes Deployment
    |
    v
Kubernetes Cluster
    |
    +-- Banking API Pod 1
    |
    +-- Banking API Pod 2
    |
    v
ClusterIP Service
    |
    v
Banking REST API

## 4. API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /accounts/{account_id} | Retrieve demo account |
| GET | /health | Application health check |
| GET | /version | Application version (v2) |

Example health response:

```json
{
  "status": "UP"
}
```

Example account response:

```json
{
  "account_id": 101,
  "account_holder": "Demo User",
  "balance": 500000,
  "currency": "INR"
}
```

Note: The /version endpoint was introduced in v2
and is not available in v1.

## 5. Run Application Locally

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn main:app --reload
```

Access Swagger documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

## 6. Docker Containerization

Build Docker image:

```bash
docker build -t banking-api:v1 .
```

Run container:

```bash
docker run -d \
  --name banking-api \
  -p 8000:8000 \
  banking-api:v1
```

Verify container:

```bash
docker ps
```

Test application:

```bash
curl http://localhost:8000/health
```

## 7. GitHub Actions CI Pipeline

The CI pipeline is triggered by:

- Push events on the main branch
- Pull requests targeting the main branch

Pipeline stages:

1. Checkout source code
2. Configure Python 3.13
3. Install dependencies
4. Execute FastAPI health test
5. Build Docker image
6. Authenticate to GHCR on push events
7. Publish SHA-tagged and latest Docker images

Container image:

ghcr.io/sauravk4699/banking-api-devops:latest

The pipeline automates testing and image publishing.

Kubernetes deployment is currently performed manually.

## 8. Kubernetes Deployment

Kubernetes configuration files:

```text
k8s/
  deployment.yaml
  service.yaml
```

Deploy application:

```bash
kubectl apply -f k8s/
```

Verify rollout:

```bash
kubectl rollout status deployment/banking-api
```

Check Pods:

```bash
kubectl get pods
```

Check Service:

```bash
kubectl get svc banking-api-service
```

The Deployment maintains two application replicas.

The ClusterIP Service exposes port 8000
within the Kubernetes cluster.

## 9. Health Checks

The Kubernetes Deployment includes:

- Readiness probe
- Liveness probe

Both probes use:

```text
GET /health
```

Readiness probes determine whether a Pod
is ready to receive traffic.

Liveness probes detect unhealthy containers
and allow Kubernetes to restart them.

## 10. Kubernetes Scaling

Scale to three replicas:

```bash
kubectl scale deployment banking-api --replicas=3
```

Verify:

```bash
kubectl get pods
```

Restore two replicas:

```bash
kubectl scale deployment banking-api --replicas=2
```

## 11. Rolling Updates

The project demonstrates application updates
using immutable Git commit SHA image tags.

Version 1:

444248f1efec9d3b596a6d73df12de261e4a5940

Version 2:

58fcd8ef5be29d10f4707b7d11275e7d59484168

Deploy version 2:

```bash
kubectl set image deployment/banking-api \
  banking-api=ghcr.io/sauravk4699/banking-api-devops:58fcd8ef5be29d10f4707b7d11275e7d59484168
```

Verify:

```bash
kubectl rollout status deployment/banking-api
```

Version 2 introduced:

```text
GET /version
```

Expected response:

```json
{
  "application": "Banking API",
  "version": "2.0.0",
  "status": "running"
}
```

## 12. Kubernetes Rollback

View deployment revisions:

```bash
kubectl rollout history deployment/banking-api
```

Rollback to the previous revision:

```bash
kubectl rollout undo deployment/banking-api
```

Verify rollout:

```bash
kubectl rollout status deployment/banking-api
```

Rollback validation:

- Previous v1 image restored
- /version returned HTTP 404
- /health returned HTTP 200
- Application remained healthy

## 13. Troubleshooting Case Study

### Issue: CrashLoopBackOff During Deployment

During a Kubernetes Deployment update,
one Pod entered CrashLoopBackOff.

Investigation commands:

```bash
kubectl get pods -o wide
kubectl describe pod <pod-name>
kubectl logs <pod-name> -c banking-api-devops --previous
```

Observed error:

```text
[Errno 98] address already in use
```

### Root Cause

The Pod contained two FastAPI containers
attempting to listen on port 8000.

Containers within the same Pod share
the same network namespace.

Both applications could not bind
to the same IP address and port.

### Resolution

The duplicate container was removed
from the Deployment specification.

After applying the correction:

- Deployment rollout succeeded
- Two Pods became Ready
- Container restarts returned to zero
- The health endpoint responded successfully

### Key Learning

Kubernetes troubleshooting requires examining:

- Pod status
- Container logs
- Deployment specifications
- Events
- Application health checks

## 14. Project Limitations

- Kubernetes deployment is currently manual.
- KodeKloud environments are temporary.
- No persistent production Kubernetes cluster is used.
- Terraform infrastructure provisioning is not yet implemented.
- GCP deployment is not yet implemented.
- Application data is synthetic and not persisted in a database.

## 15. Future Enhancements

- Automated Kubernetes deployment
- Terraform infrastructure provisioning
- Google Cloud deployment
- Prometheus and 
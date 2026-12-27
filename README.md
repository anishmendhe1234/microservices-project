# Microservices Deployment on Kubernetes

A beginner-friendly DevOps project demonstrating how to build, containerize, and deploy a frontend and backend microservices application using Docker and Kubernetes.

## Project Overview

This project contains two microservices:

- **Frontend:** Nginx-based static web application.
- **Backend:** Python Flask REST API.

Both services are containerized using Docker, pushed to Docker Hub, and deployed on a Kubernetes cluster.

## Architecture

```text
                 User / Browser
                       |
                       |
                 NodePort :30080
                       |
                       v
              Frontend Service
                       |
                       v
              Frontend Pods
                 (Nginx)
                       |
                       | /api/
                       v
              Backend Service
                 (ClusterIP)
                       |
                       v
              Backend Pods
                 (Flask)
                  Port 5000
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Linux / RHEL | Operating system |
| Git & GitHub | Source code management |
| Docker | Containerization |
| Docker Hub | Container image registry |
| Kubernetes | Container orchestration |
| Nginx | Frontend web server and reverse proxy |
| Python Flask | Backend REST API |

## Project Structure

```text
microservices-project/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── nginx.conf
│   └── Dockerfile
│
└── kubernetes/
    ├── backend-dep.yml
    ├── backend-svc.yml
    ├── frontend-dep.yml
    └── frontend-svc.yml
```

## Backend API

The Flask backend provides the following endpoints:

| Endpoint | Description |
|---|---|
| `/` | Backend welcome message |
| `/health` | Health check |
| `/api/users` | Returns sample user data |

Backend runs on port `5000`.

## Docker Images

The application images are published on Docker Hub.

**Backend:**
```bash
docker pull anishmendhe12/micro-backend:v1
```

**Frontend:**
```bash
docker pull anishmendhe12/micro-frontend:v2
```

## Kubernetes Deployment

The application is deployed using Kubernetes Deployments and Services.

### 1. Deploy Backend

```bash
kubectl apply -f kubernetes/backend-dep.yml
kubectl apply -f kubernetes/backend-svc.yml
```

### 2. Deploy Frontend

```bash
kubectl apply -f kubernetes/frontend-dep.yml
kubectl apply -f kubernetes/frontend-svc.yml
```

### 3. Verify Deployments

```bash
kubectl get deployments
kubectl get pods -o wide
kubectl get services
```

### 4. Verify Services and Endpoints

```bash
kubectl get endpoints
```

### 5. Access the Application

The frontend is exposed through a Kubernetes NodePort Service.

```text
http://<WORKER-NODE-IP>:30080
```

Make sure the required NodePort is allowed in the AWS Security Group.

## Testing

Check the frontend application in your browser.

Test the backend through the frontend reverse proxy:

```bash
curl http://<WORKER-NODE-IP>:30080/api/
```

Check backend health from inside the cluster using a temporary curl pod if required:

```bash
kubectl run curl-test --image=curlimages/curl:latest --rm -it --restart=Never -- curl http://backend:5000/health
```

Expected backend health response:

```json
{
  "status": "healthy"
}
```

## Key DevOps Concepts Practiced

- Creating Docker images using Dockerfiles.
- Running containers and configuring Docker networking.
- Pushing images to Docker Hub.
- Creating Kubernetes Deployments.
- Managing multiple Pod replicas.
- Exposing applications using Kubernetes Services.
- Using ClusterIP and NodePort.
- Service discovery and DNS inside Kubernetes.
- Configuring Nginx as a reverse proxy.
- Troubleshooting image pull errors and CrashLoopBackOff.
- Verifying Pods, Services, and Endpoints.

## Future Improvements

- Integrate Jenkins for CI/CD automation.
- Automate Docker image builds.
- Push updated images to Docker Hub automatically.
- Automate Kubernetes deployments.
- Add monitoring and logging.
- Implement Helm charts.

## Author

**Anish Mendhe**

GitHub: https://github.com/anishmendhe1234

---

*This project is built as a hands-on learning exercise to understand real-world DevOps workflows using Docker and Kubernetes.*

# FlaskAPI + MySQL Homelab Deployment (DevOps Portfolio)

This project demonstrates a robust, enterprise-style DevOps workflow for deploying a Flask API backed by MySQL, utilizing HAProxy for load balancing and Nginx for application serving.

## Architecture

![Architecture](docs/architecture_diagram.png)

The system consists of:
1.  **HAProxy**: Ingress Load Balancer.
2.  **App Servers (xN)**: Nginx reverse proxy + Gunicorn/Flask App.
3.  **Database**: MySQL Server.

## Directory Structure

- `backend/`: Python Flask source code.
- `infra/`: Configuration for Nginx, HAProxy, Systemd, and Cloud-Init.
- `scripts/`: Operational scripts for setup and deployment.
- `docs/`: Documentation and diagrams.

## Quick Start (Local Dev)

1.  Navigate to `backend`.
2.  Install dependencies: `pip install -r requirements.txt`.
3.  Run: `flask run`.

## Deployment (Homelab)

1.  **Provision VMs**: Use the `infra/cloud-init/user-data.yaml` to provision App VMs.
2.  **Setup**: Run `scripts/setup_app.sh` on App VMs.
3.  **Load Balancer**: Configure HAProxy with `infra/haproxy/haproxy.cfg`.
4.  **Database**: Ensure MySQL is running and accessible (update connection string in `config.py` or env vars).

## API Endpoints

- `GET /health`: Service health check.
- `GET /users`: List users.
- `POST /users`: Create user.
- `GET /loans`: List loans.
- `POST /loans`: Create loan application.

## 12-Factor App Principles adhered to:
- **Codebase**: Tracked in Git.
- **Config**: Environment variables.
- **Backing Services**: Database treated as attached resource.

# GenAI DevOps Assistant

A Kubernetes-native assistant that analyzes logs using Ollama LLM.

## Features
- FastAPI backend with `/analyze` endpoint
- Simple web UI
- Ollama container for LLM responses
- Dockerized & deployed via Helm
- Prometheus metrics, Grafana dashboards, Loki logs

## Setup
1. Create KIND cluster
2. Install Prometheus, Grafana, Loki
3. Build & push Docker images:

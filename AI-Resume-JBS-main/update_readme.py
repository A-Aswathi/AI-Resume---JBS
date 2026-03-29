from pathlib import Path

readme = Path("README.md")
text = readme.read_text()
marker = "### Docker"
block = """### Docker

1. **Build the image**
   ```bash
   docker build -t resume-match-app:latest .
   ```

2. **Run locally**
   ```bash
   docker run --rm -p 5000:5000 --env-file .env resume-match-app:latest
   ```

3. **Alternative: Docker Compose**
   ```bash
   docker compose up --build
   ```

You can override configuration (port, debug mode) by editing `.env` before building or by passing additional `-e` flags to `docker run`. The container exposes port `5000` and uses `gunicorn` for production readiness.

### Kubernetes

#### Prerequisites
- A registry (Docker Hub, ECR, GCR, etc.) with the container image pushed under a tag such as `your-registry/resume-match:latest`.
- A Kubernetes cluster with `kubectl` access.
- A secret that supplies `OPENAI_API_KEY` and any other sensitive variables.

#### Deployment
1. Create or replace the secret (`k8s/secret-sample.yaml` shows the expected key name).
   ```bash
   kubectl create secret generic resume-match-secret \
     --from-literal=OPENAI_API_KEY=$OPENAI_API_KEY --dry-run=client -o yaml | kubectl apply -f -
   ```
2. Apply the deployment and service manifests.
   ```bash
   kubectl apply -f k8s/deployment.yaml -f k8s/service.yaml
   ```

#### Accessing the Service
- Use a `kubectl port-forward service/resume-match 5000:80` command to test locally.
- For production, expose the service via an Ingress or a LoadBalancer by wrapping `k8s/service.yaml` with the desired type.
"""

idx = text.find(marker)
if idx == -1:
    raise SystemExit("Docker section not found")

readme.write_text(text[: idx] + "\n" + block + "\n")

# Cloud Run Deployment Guide

## Prerequisites
- Google Cloud SDK installed
- Docker installed (for local testing)
- Project ID configured

## Local Testing

```bash
# Build
docker build -t magnetic-sim .

# Run locally
docker run -p 8080:8080 magnetic-sim

# Visit http://localhost:8080
```

## Deploy to Cloud Run

### Option 1: Direct Deploy (Recommended)

```bash
# Set your project
gcloud config set project YOUR_PROJECT_ID

# Deploy directly from source
gcloud run deploy magnetic-sim \
  --source . \
  --platform managed \
  --region asia-northeast1 \
  --allow-unauthenticated
```

### Option 2: Via Container Registry

```bash
# Set variables
PROJECT_ID=YOUR_PROJECT_ID
REGION=asia-northeast1
IMAGE=gcr.io/$PROJECT_ID/magnetic-sim

# Build and push
docker build -t $IMAGE .
docker push $IMAGE

# Deploy
gcloud run deploy magnetic-sim \
  --image $IMAGE \
  --platform managed \
  --region $REGION \
  --allow-unauthenticated
```

## Configuration Options

| Option | Default | Description |
|--------|---------|-------------|
| `--memory` | 256Mi | Memory allocation |
| `--cpu` | 1 | CPU allocation |
| `--min-instances` | 0 | Minimum instances (0 = scale to zero) |
| `--max-instances` | 100 | Maximum instances |

## Estimated Cost

- **Scale to zero**: No cost when not in use
- **Per request**: ~$0.00001 per request
- **Free tier**: 2 million requests/month free

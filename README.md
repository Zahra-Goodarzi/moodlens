# 🧠 MoodLens — Containerized AI Sentiment Analysis API

A lightweight, production-oriented REST API for sentiment analysis using a pretrained Transformer model, FastAPI, Docker, Docker Compose, and Redis.

---

## 📌 Overview

**MoodLens** is a containerized AI inference service that analyzes the sentiment of natural-language text and returns the predicted sentiment together with a confidence score.

The project was designed to demonstrate how a pretrained machine-learning model can be exposed as a reliable API and packaged into a reproducible, multi-service development environment using Docker.

Rather than focusing only on model inference, the project demonstrates several practical software-engineering and containerization concepts commonly used when deploying AI applications.

---

## ✨ Features

- 🤖 Pretrained Transformer model for sentiment classification
- ⚡ FastAPI REST API for AI inference
- 📚 Automatic interactive API documentation with Swagger UI
- 🐳 Dockerized application with a custom Dockerfile
- 🔗 Multi-container environment using Docker Compose
- ⚙️ Environment-based model configuration
- 🔴 Redis service integrated into the Compose environment
- ❤️ Application health-check endpoint
- 🌐 Container-to-container networking
- 🔄 Reproducible application environment
- 🛠️ Structured for future CI/CD and cloud deployment

---

## 🏗️ Architecture

```text
                         Client
                           │
                           │ HTTP
                           ▼
                  ┌──────────────────┐
                  │     FastAPI      │
                  │    REST API      │
                  └────────┬─────────┘
                           │
                           ▼
                  ┌──────────────────┐
                  │   Transformer    │
                  │    AI Model      │
                  └────────┬─────────┘
                           │
                           ▼
                     Prediction
                           │
                           │
             ┌─────────────┴─────────────┐
             │       Docker Compose      │
             │                           │
             │  ┌─────────────────────┐  │
             │  │    API Container    │  │
             │  │                     │  │
             │  │ FastAPI + AI Model  │  │
             │  └──────────┬──────────┘  │
             │             │             │
             │             ▼             │
             │  ┌─────────────────────┐  │
             │  │   Redis Container   │  │
             │  └─────────────────────┘  │
             │                           │
             └───────────────────────────┘
```

### Request Flow

1. A client sends text to the `/analyze` endpoint.
2. FastAPI receives and validates the request.
3. The Transformer model performs inference.
4. The API returns the predicted sentiment and confidence score.
5. Redis is available as a supporting service within the Docker Compose network.

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Application and inference logic |
| **FastAPI** | REST API framework |
| **Uvicorn** | ASGI application server |
| **Hugging Face Transformers** | Pretrained NLP model and inference pipeline |
| **PyTorch** | Machine-learning backend |
| **Docker** | Application containerization |
| **Docker Compose** | Multi-container orchestration |
| **Redis** | In-memory data/cache service |
| **Git/GitHub** | Version control and project hosting |

---

## 📁 Project Structure

```text
moodlens/
│
├── main.py                  # FastAPI application and AI inference logic
├── requirements.txt         # Python dependencies
├── Dockerfile               # Docker image definition
├── docker-compose.yml       # Multi-container application configuration
├── .dockerignore            # Files excluded from Docker build context
├── .gitignore               # Files excluded from Git
└── README.md                # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

Make sure the following are installed:

- Python 3.11+
- Docker Desktop
- Git

Verify Docker installation:

```bash
docker --version
docker compose version
```

---

# 💻 Running Locally

Running the application directly with Python is useful for development and debugging before introducing containers.

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd moodlens
```

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

---

# 🐳 Running with Docker

Docker packages the application and its dependencies into a reproducible environment.

### 1. Build the image

From the project root:

```bash
docker build -t moodlens .
```

### 2. Run the container

```bash
docker run -p 8000:8000 moodlens
```

The API is now available at:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

### 3. View running containers

```bash
docker ps
```

### 4. View application logs

```bash
docker logs <container_id>
```

### 5. Stop the container

```bash
docker stop <container_id>
```

---

# 🐳🐳 Running with Docker Compose

Docker Compose defines the application's services and their configuration in a single file.

Start the complete environment:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up -d --build
```

View running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

View API logs:

```bash
docker compose logs api
```

Stop and remove the Compose environment:

```bash
docker compose down
```

---

# 🔌 API

## Health Check

### `GET /health`

Used to determine whether the API is running correctly.

Example response:

```json
{
  "status": "healthy"
}
```

---

## Sentiment Analysis

### `POST /analyze`

Analyzes the sentiment of a text input.

### Example

Input:

```text
I finally finished my thesis! I'm exhausted but extremely happy.
```

Example response:

```json
{
  "text": "I finally finished my thesis! I'm exhausted but extremely happy.",
  "sentiment": "POSITIVE",
  "confidence": 0.99
}
```

> Confidence values are model outputs and should not be interpreted as calibrated probabilities without additional calibration and evaluation.

---

# 📚 Interactive API Documentation

FastAPI automatically generates interactive OpenAPI documentation.

After starting the application, open:

```text
http://localhost:8000/docs
```

This allows API endpoints to be tested directly from the browser without requiring an external API client.

---

# ⚙️ Configuration

The AI model is configurable through an environment variable rather than being tightly coupled to the application code.

Example:

```bash
docker run \
  -p 8000:8000 \
  -e MODEL_NAME=distilbert-base-uncased-finetuned-sst-2-english \
  moodlens
```

The default model is:

```text
distilbert-base-uncased-finetuned-sst-2-english
```

This approach makes it possible to change configuration between development, testing, and production environments without modifying the application source code.

> Never commit API keys, passwords, tokens, or other secrets to the repository.

---

# 🐳 Docker Concepts Demonstrated

This project intentionally demonstrates several core Docker concepts.

### Dockerfile

Defines how the application image is built, including:

- Base Python image
- Working directory
- Python dependencies
- Application files
- Container startup command

### Docker Image

The application and its runtime dependencies are packaged into a reproducible image.

### Docker Container

The image is executed as an isolated container.

### Port Mapping

The FastAPI service listens on port `8000` inside the container and is exposed through the host using:

```bash
-p 8000:8000
```

### Environment Variables

Application configuration such as the model name is supplied through environment variables.

### Docker Compose

Compose is used to define and run multiple services as a single application environment.

### Container Networking

The API and Redis services communicate through the Docker Compose network using service names.

### Health Checks

The `/health` endpoint provides a lightweight mechanism for checking application availability.

### Volumes

Docker volumes provide a mechanism for persisting data independently of a container's lifecycle and can be used when persistent storage is required.

---

# 🧪 Example Workflow

A typical development workflow is:

```text
Write Code
    │
    ▼
Run Locally
    │
    ▼
Test API
    │
    ▼
Build Docker Image
    │
    ▼
Run Container
    │
    ▼
Inspect Logs
    │
    ▼
Run with Docker Compose
    │
    ▼
Validate Services
```

---

# 🔍 Troubleshooting

### Check running containers

```bash
docker ps
```

### Check all containers

```bash
docker ps -a
```

### Inspect logs

```bash
docker logs <container_id>
```

### Inspect Compose services

```bash
docker compose ps
```

### View Compose logs

```bash
docker compose logs
```

### Rebuild the application

```bash
docker compose up --build
```

### Stop the environment

```bash
docker compose down
```

---

# 🎯 Learning Objectives

This project was built to gain practical experience with the deployment side of AI engineering, particularly the transition from a local machine-learning application to a reproducible containerized service.

The main learning objectives were:

- Serving a pretrained ML model through a REST API
- Building an API with FastAPI
- Creating Docker images with Dockerfiles
- Understanding the relationship between images and containers
- Managing container ports
- Using environment variables for configuration
- Running multiple services with Docker Compose
- Understanding container networking
- Working with health checks
- Debugging containerized applications through logs and CLI tools
- Structuring an AI project for reproducibility and future deployment

---

# 🚧 Future Improvements

Potential next steps include:

- [ ] Add automated unit and integration tests
- [ ] Implement Redis-based prediction caching
- [ ] Add PostgreSQL for persistent prediction history
- [ ] Add request validation and rate limiting
- [ ] Add structured application logging
- [ ] Add CI/CD using GitHub Actions
- [ ] Publish the Docker image to a container registry
- [ ] Deploy the service to a cloud platform
- [ ] Add authentication and authorization
- [ ] Add a lightweight web frontend
- [ ] Add model evaluation and monitoring
- [ ] Support multiple NLP models

---

# 👤 Author

**[Your Name]**

Master's student in Computer Science and Engineering with an interest in AI/ML Engineering and production-oriented AI systems.

[GitHub](https://github.com/<YOUR_USERNAME>) · [LinkedIn](https://www.linkedin.com/in/<YOUR_USERNAME>/)

---

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.
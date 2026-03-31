# adk-gemini-text-classifier

> **Production-ready AI agent for text classification using Google Agent Development Kit (ADK) and FastAPI, optimized for Google Cloud Run.**

## Description

This project demonstrates a clean, minimal, and fully operational text classification agent leveraging the **Google Agent Development Kit (ADK)** and the Gemini model. It exposes a single HTTP POST endpoint via FastAPI to classify input text as either `positive`, `negative`, or `neutral`. It is architectured for direct deployment to Google Cloud Run, fulfilling the core criteria for production AI applications.

## Features

- **Google ADK Integration**: Uses `google.adk.agents.Agent` and `InMemoryRunner` for structured agent orchestration instead of raw API calls.
- **Gemini Model**: Harnesses the lightweight and fast `gemini-2.5-flash` model via the ADK natively.
- **FastAPI Backend**: Fast, asynchronous REST API with built-in Pydantic validation.
- **Production-Ready**: Includes standardized logging, robust error handling, health checks, and a Cloud Run optimized Dockerfile.
- **Seamless Setup**: Automatically supports both `GEMINI_API_KEY` and `GOOGLE_API_KEY` environment variables.

## Tech Stack

- **Python 3.11+**
- **Google Agent Development Kit (ADK)** (`google-adk`)
- **FastAPI** & **Uvicorn**
- **Docker**
- **Google Cloud Run**

## Architecture

The project consists of two primary components:
1.  **AI Agent (`agent.py`)**: Uses the Google ADK abstraction to define a dedicated agent (`Agent` class) with explicit instructions, leveraging the `Gemini` model component. Interacting with the agent is handled through an `InMemoryRunner`, simulating a production-grade agent lifecycle.
2.  **API Service (`main.py`)**: Provides a unified HTTP boundary using FastAPI. It parses incoming JSON requests, routes the extracted text to the ADK Agent, sanitizes the LLM response to ensure deterministic schema compliance, and returns structured JSON.

## API Usage

### Endpoint Setup and Info
- **URL**: `http://localhost:8080/classify`
- **Method**: `POST`
- **Content-Type**: `application/json`

### Usage Example

**Request:**
```json
{
  "text": "The new features in this product are incredibly useful and saved me hours of work!"
}
```

**cURL Command:**
```bash
curl -X POST http://localhost:8080/classify \
     -H "Content-Type: application/json" \
     -d '{"text": "The new features in this product are incredibly useful and saved me hours of work!"}'
```

**Response:**
```json
{
  "category": "positive"
}
```

## Local Development

### Prerequisites
- Python 3.11+
- A valid Google Gemini API Key.

### 1. Set Environment Variables
You must set your Gemini API key. The application accepts either `GEMINI_API_KEY` or `GOOGLE_API_KEY`.

**Linux/macOS:**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

### 2. Install Dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Server
```bash
uvicorn main:app --reload --port 8080
```
Navigate to `http://localhost:8080/docs` to view the interactive Swagger UI.

## Deployment Instructions (Google Cloud Run)

Follow these steps to deploy the container to Google Cloud Run.

### 1. Authenticate with Google Cloud
Ensure the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) is installed.
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

### 2. Deploy directly from source to Cloud Run
Using Cloud Build, Google Cloud will automatically build your Dockerfile and deploy it.

```bash
gcloud run deploy gemini-adk-classifier \
    --source . \
    --region us-central1 \
    --allow-unauthenticated \
    --set-env-vars="GEMINI_API_KEY=your_api_key_here"
```
*(Optionally, use Google Secret Manager for production API keys instead of inline variables.)*

### Live Demo
_Placeholder: [https://gemini-adk-classifier-abcdef-uc.a.run.app/docs](https://gemini-adk-classifier-abcdef-uc.a.run.app/docs)_

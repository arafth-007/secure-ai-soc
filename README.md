# Secure AI SOC Analyst

A lightweight AI-assisted Security Operations Center (SOC) alert analysis prototype built with Python, FastAPI, and Ollama.

## Project Overview

Secure AI SOC Analyst combines rule-based security detection with a locally running Large Language Model (LLM).

The project aims to help security analysts understand suspicious alerts, identify possible threats, and receive investigation recommendations.

## Features

- Rule-based detection of suspicious login activity.
- AI-assisted security alert explanations.
- Local LLM integration using Ollama and Qwen 2.5 (0.5B).
- Prompt-injection resistance experiments.
- Separate rule-based and AI analysis endpoints.
- Combined alert analysis endpoint.

## Technology Stack

- Python
- FastAPI
- Ollama
- Qwen 2.5 (0.5B)
- Pydantic
- Uvicorn

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Project status |
| `POST /analyze` | Basic rule-based analysis |
| `POST /ai-analyze` | AI-powered analysis |
| `POST /secure-analyze` | Rule-based detection |
| `POST /full-analysis` | Combined AI and rule-based analysis |

## Example Alert

```json
{
  "description": "50 failed login attempts from IP 192.168.1.50 within 2 minutes."
}
```

## Example Detection

- Threat: Possible Brute Force Attack
- Severity: HIGH
- Evidence: 50 failed login attempts detected.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/arafth-007/secure-ai-soc.git
cd secure-ai-soc
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn ollama requests
```

### 4. Install and start Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull qwen2.5:0.5b
```

### 5. Start the API

```bash
uvicorn app:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## Research Experiments

The prototype includes initial experiments involving:

1. Normal login activity.
2. Repeated failed login attempts.
3. Prompt injection inside security alert descriptions.
4. Comparison between rule-based detection and AI-generated explanations.

Initial observations suggest that an LLM can produce inaccurate explanations or unsupported claims. Rule-based detection provides a separate evidence-based baseline.

## Limitations

- This is an experimental student prototype.
- It does not currently collect live security events.
- Detection rules cover only limited alert patterns.
- AI-generated analysis may contain errors.
- Prompt instructions alone do not guarantee prompt-injection protection.
- Human verification is required before taking security actions.

## Future Improvements

- Structured alert parsing.
- Improved detection rules.
- Prompt-injection evaluation dataset.
- Structured AI responses.
- Security dashboard.
- Integration with SIEM platforms.
- Quantitative evaluation of detection accuracy.

## Disclaimer

This project is intended for educational and cybersecurity research purposes. It is not a production-ready SOC platform. Always validate alerts and recommendations against original security logs.

## Author

Cybersecurity Research Project — Secure AI SOC Analyst.

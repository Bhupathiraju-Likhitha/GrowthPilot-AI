# GrowthPilot AI

GrowthPilot AI is a full-stack growth intelligence app that combines a FastAPI backend, a Vite + React frontend, local Ollama AI generation, and Hindsight memory retention. The product is designed to help founders capture business context, ask growth questions, and receive guidance grounded in saved memories.

## What this project includes

- FastAPI backend with business, dashboard, chat, and timeline endpoints
- React + Vite frontend with a modern, animated experience
- Local Ollama integration using the model configured in the backend environment file
- Hindsight memory integration for preserving business context and conversation insights
- A simple local development workflow for Windows Command Prompt (CMD)

## Project structure

- backend/ - FastAPI application and environment configuration
- frontend/ - React/Vite client
- plan.md - project plan reference

## Prerequisites

Install the following before running the app:

- Python 3.10+
- Node.js 18+
- Ollama installed locally
- A working Ollama model such as llama3:latest

### Install Ollama model

Open a terminal and run:

```cmd
ollama pull llama3:latest
```

## Environment configuration

The backend reads environment variables from backend/.env. Make sure the file includes values for:

- OLLAMA_URL
- OLLAMA_MODEL
- HINDSIGHT_API_KEY
- HINDSIGHT_BASE_URL
- HINDSIGHT_BANK_ID

Example:

```env
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3:latest
HINDSIGHT_API_KEY=your_key_here
HINDSIGHT_BASE_URL=https://api.hindsight.vectorize.io
HINDSIGHT_BANK_ID=GrowthPilot
```

## Running the project in Windows CMD

Open Command Prompt and run these commands from the project root.

### 1) Go to the project folder

```cmd
cd /d C:\Users\blikh\OneDrive\Desktop\GrowthPilot AI
```

### 2) Create and activate the virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### 3) Install backend dependencies

```cmd
cd backend
pip install -r requirements.txt
```

### 4) Install frontend dependencies

```cmd
cd ..\frontend
npm install
```

### 5) Start the backend

Open a new CMD window and run:

```cmd

cd /d C:\Users\blikh\OneDrive\Desktop\GrowthPilot AI\backend
.venv\Scripts\activate.bat
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 6) Start the frontend

Open another CMD window and run:

```cmd
cd /d C:\Users\blikh\OneDrive\Desktop\GrowthPilot AI\frontend
npm run dev -- --host 127.0.0.1
```

### 7) Open the app

- Frontend: http://127.0.0.1:5173/
- Backend API: http://127.0.0.1:8000/

## Useful commands

### Backend smoke test

```cmd
cd /d C:\Users\blikh\OneDrive\Desktop\GrowthPilot AI\backend
.venv\Scripts\activate.bat
python smoke_test.py
```

### Frontend production build

```cmd
cd /d C:\Users\blikh\OneDrive\Desktop\GrowthPilot AI\frontend
npm run build
```

## Notes

- If Ollama is not responding, confirm it is running locally and that the model exists.
- If Hindsight is unavailable, the app still remains functional locally through the current fallback-safe behavior in the backend.
- The frontend is designed to feel modern and polished, with animated panels and a glassmorphism style.
